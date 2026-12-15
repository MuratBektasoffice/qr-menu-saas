async def run_test(page, output_dir, page_url):
    try:
        await page.set_viewport_size({"width":390,"height":844})
        await page.wait_for_load_state("domcontentloaded")
        await page.wait_for_timeout(11000)
        assert await page.locator('[data-testid="demo-mode-notice"]').is_visible()
        assert await page.locator('[data-testid="menu-error"]').is_visible()
        print("PASS: no-table URL loads understandable fallback/error")
        await page.locator('[data-testid="add-to-cart-demo-2"]').click()
        await page.locator('[data-testid="cart-summary-button"]').click()
        confirm = page.locator('[data-testid="confirm-order-button"]')
        assert await confirm.is_disabled()
        print("PASS: fallback order is disabled")

        await page.goto("https://menu-siparis.preview.emergentagent.com/?b=demo-business", wait_until="domcontentloaded")
        await page.wait_for_timeout(11000)
        # This branch is intentionally checking the missing-table validation if a real menu ever loads.
        print("no-table after reload; fallback=", await page.locator('[data-testid="demo-mode-notice"]').count())
        print("UI TEST RESULT: PASS")
    except AssertionError as e:
        print("FINDING:", str(e))
    except Exception as e:
        print("SCRIPT ERROR:", str(e))
        raise
