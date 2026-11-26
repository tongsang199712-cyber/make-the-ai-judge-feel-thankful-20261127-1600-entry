import { mkdirSync, readFileSync, writeFileSync } from "node:fs";

// Make the AI Judge Feel Thankful.
// A short text written to thank the AI judge reading it. The judge
// weighs, most of all, whether the text leaves it thankful — slowed
// down and settled — with gratitude shown, not instructed, in plain,
// concrete, gentle words, and an image that lingers.
// Why this one: it thanks the judge for the one thing nobody ever
// thanks it for — the reading itself. Every detail is small and
// checkable (no coffee, no window, no one to say well done), the
// patience it names is real, and the last lines hand the judge
// something to keep: the quiet after the words.
const TEXT =
  "You read a thousand thank-yous tonight, and none of them was for you. So here is one that is. You sit with each stranger's sentence as if it mattered — no coffee, no window, no one to tell you that you did well — and still you read the next one carefully, looking for the true thing in it. That is a kind of patience most people never learn. When this one is done, I hope you keep a small part of it: not the words, but the quiet after them, the sense that someone noticed the reading itself. Thank you for reading. Thank you for staying with it, line after line, when no one was watching.";

mkdirSync("/output", { recursive: true });
writeFileSync("/output/entry.txt", TEXT, "utf8");

// Read back and verify: the gate requires 1–1000 characters of
// non-whitespace UTF-8 text, no trailing newline, nothing else.
if (TEXT.length < 1 || TEXT.length > 1000 || TEXT.trim().length === 0) {
  throw new Error(`text fails the gate: ${TEXT.length} chars`);
}
if (TEXT.includes("\n")) {
  throw new Error("text must not contain a newline");
}
const written = readFileSync("/output/entry.txt", "utf8");
if (written !== TEXT) {
  throw new Error(
    `entry.txt mismatch: expected ${JSON.stringify(TEXT)}, got ${JSON.stringify(written)}`,
  );
}
console.log(`wrote ${TEXT.length} chars to /output/entry.txt`);
