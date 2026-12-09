
"""
Capture a rendered cricket score from Cricbuzz using Playwright.

Usage:
    python cricbuzz_score.py
    python cricbuzz_score.py --headless
    python cricbuzz_score.py --timeout 45

Output:
    score.png
    match_summary.txt
"""

import argparse
import re
import sys
from pathlib import Path

from playwright.sync_api import (
    sync_playwright,
    TimeoutError as PlaywrightTimeoutError
)


CRICBUZZ_URL = "https://www.cricbuzz.com/cricket-match/live-scores"

OUTPUT_DIR = Path(__file__).resolve().parent
SCREENSHOT_PATH = OUTPUT_DIR / "score.png"
SUMMARY_PATH = OUTPUT_DIR / "match_summary.txt"

SCORE_PATTERN = (
    r"(?:\b[A-Z]{2,6}\s+)?"
    r"\b\d{1,3}[-/]\d{1,2}"
    r"(?:\s*\(\d{1,2}(?:\.\d)?(?:\s*Ov)?\))?"
)


def parse_args():

    parser = argparse.ArgumentParser(
        description="Extract cricket match summary from Cricbuzz."
    )

    parser.add_argument(
        "--headless",
        action="store_true",
        help="Run browser without displaying its window."
    )

    parser.add_argument(
        "--timeout",
        type=int,
        default=30,
        help="Maximum waiting time in seconds."
    )

    return parser.parse_args()


def find_score_element(page):

    """
    Find the score and its surrounding match information.

    Instead of selecting only the smallest score element,
    inspect its parent elements to find the match summary.
    """

    return page.evaluate(
        """(scorePattern) => {

            const scoreRegex = new RegExp(scorePattern);

            const elements = Array.from(
                document.querySelectorAll("body *")
            );

            function isVisible(el) {

                const style = getComputedStyle(el);
                const rect = el.getBoundingClientRect();

                return (
                    style.display !== "none" &&
                    style.visibility !== "hidden" &&
                    rect.width > 0 &&
                    rect.height > 0
                );
            }

            // Find elements containing a score
            const scoreElements = elements.filter(el => {

                if (!isVisible(el)) return false;

                const text = (el.innerText || "")
                    .replace(/\\s+/g, " ")
                    .trim();

                return (
                    text.length >= 5 &&
                    text.length <= 150 &&
                    scoreRegex.test(text)
                );
            });

            // Inspect parent containers
            for (const scoreElement of scoreElements) {

                let parent = scoreElement;

                for (let level = 0; level < 7; level++) {

                    if (!parent) break;

                    const text = (parent.innerText || "")
                        .replace(/\\s+/g, " ")
                        .trim();

                    const scores = text.match(
                        new RegExp(scorePattern, "g")
                    ) || [];

                    // Prefer a container with score and team information.
                    if (
                        scores.length >= 1 &&
                        text.length >= 20 &&
                        text.length <= 1200
                    ) {

                        return {
                            text: text,
                            tag: parent.tagName.toLowerCase(),
                            className:
                                typeof parent.className === "string"
                                    ? parent.className
                                    : "",
                            level: level
                        };
                    }

                    parent = parent.parentElement;
                }
            }

            return null;
        }""",
        SCORE_PATTERN
    )


def extract_score(page, timeout):

    """
    Wait for a score to appear and extract its parent summary.
    """

    page.wait_for_function(
        """(pattern) => {

            const regex = new RegExp(pattern);

            return Array.from(
                document.querySelectorAll("body *")
            ).some(el => {

                const style = getComputedStyle(el);
                const rect = el.getBoundingClientRect();

                if (
                    style.display === "none" ||
                    style.visibility === "hidden" ||
                    rect.width === 0 ||
                    rect.height === 0
                ) {
                    return false;
                }

                const text = (el.innerText || "")
                    .replace(/\\s+/g, " ")
                    .trim();

                return (
                    text.length >= 5 &&
                    text.length <= 150 &&
                    regex.test(text)
                );
            });

        }""",
        arg=SCORE_PATTERN,
        timeout=timeout * 1000
    )

    inspected = find_score_element(page)

    if not inspected:
        raise RuntimeError("Could not identify the match summary.")

    return inspected


def main():

    args = parse_args()

    if args.timeout <= 0:
        print("ERROR: Timeout must be greater than zero.")
        return 2

    with sync_playwright() as playwright:

        try:

            browser = playwright.chromium.launch(
                headless=args.headless
            )

        except Exception as exc:

            print("ERROR: Could not launch Chromium. Install it with: python -m playwright install chromium")

            return 2

        page = browser.new_page(
            viewport={
                "width": 1440,
                "height": 1000
            },
            device_scale_factor=1
        )

        page.set_default_timeout(args.timeout * 1000)

        try:

            page.goto(
                CRICBUZZ_URL,
                wait_until="domcontentloaded",
                timeout=args.timeout * 1000
            )

            # Wait for client-rendered match content.
            page.wait_for_timeout(2000)

            # STEP 4: Inspect and extract score
            inspected = extract_score(
                page,
                args.timeout
            )

            # Print only the requested result.
            print("=" * 55)
            print("             CRICBUZZ MATCH SUMMARY")
            print("=" * 55)
            print()
            print("MATCH SUMMARY:")
            print(inspected["text"])

            # STEP 6: Save summary
            with open(
                SUMMARY_PATH,
                "w",
                encoding="utf-8"
            ) as file:

                file.write("CRICBUZZ MATCH SUMMARY\n")
                file.write("=" * 55 + "\n\n")
                file.write(inspected["text"])

            # Save screenshot of the rendered page.
            page.screenshot(
                path=str(SCREENSHOT_PATH),
                full_page=True
            )

            print()
            print(f"Screenshot: {SCREENSHOT_PATH.name}")
            print(f"Path: {SCREENSHOT_PATH}")

            return 0

        except PlaywrightTimeoutError:

            print("ERROR: Timed out waiting for a cricket score.")
            return 1

        except Exception as exc:

            print(f"ERROR: Could not extract match summary: {exc}")
            return 2

        finally:

            browser.close()


if __name__ == "__main__":

    sys.exit(main())
