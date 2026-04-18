import { expect, test } from '@playwright/test';

test('upload page renders', async ({ page }) => {
  await page.goto('/upload');

  await expect(
    page.getByRole('heading', { name: 'Poster upload and analysis' })
  ).toBeVisible();
  await expect(page.getByLabel('Poster image')).toBeVisible();
});
