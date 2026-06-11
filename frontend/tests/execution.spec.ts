import { test, expect } from "@playwright/test";

test("Python execution workflow", async ({ page }) => {

  await page.goto(
    "http://localhost:3000/editor"
  );

  await expect(
    page.getByText("Code Editor")
  ).toBeVisible();

  await page.getByRole("button", {
    name: "Run Code"
  }).click();

  await expect(
    page.locator("pre")
  ).not.toBeEmpty({
    timeout: 15000
  });

});