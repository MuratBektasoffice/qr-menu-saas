async def run_test(page, output_dir, page_url):
    try:
        await page.set_viewport_size({"width":390,"height":844})
        await page.goto("https://menu-siparis.preview.emergentagent.com/?t=12", wait_until="domcontentloaded")
        await page.wait_for_timeout(1200)
        assert await page.locator('[data-testid="demo-mode-notice"]').is_visible()
        assert await page.locator('[data-testid="menu-loading"]').count() == 0
        assert await page.locator('.menu-item').count() == 4
        print("PASS: missing business parameter enters demo menu")
        await page.locator('[data-testid="category-drinks"]').click()
        assert await page.locator('.menu-item').count() == 1
        print("PASS: demo category filtering")
        await page.locator('[data-testid="add-to-cart-demo-3"]').click()
        await page.locator('[data-testid="cart-summary-button"]').click()
        assert await page.locator('[data-testid="cart-drawer"]').is_visible()
        print("PASS: demo cart opens")
        print("UI TEST RESULT: PASS")
    except AssertionError as e:
        print("FINDING:", str(e))
    except Exception as e:
        print("SCRIPT ERROR:", str(e))
        raise
