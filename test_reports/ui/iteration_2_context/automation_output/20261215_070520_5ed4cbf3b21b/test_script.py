async def run_test(page, output_dir, page_url):
    import time

    try:
        await page.set_viewport_size({"width": 1920, "height": 1080})
        started = time.monotonic()
        await page.goto("https://menu-siparis.preview.emergentagent.com/?b=demo-business&t=12", wait_until="domcontentloaded")
        await page.wait_for_selector('[data-testid="menu-title"]', timeout=10000)
        await page.wait_for_timeout(6500)
        elapsed = time.monotonic() - started
        print(f"Context load completed in {elapsed:.2f}s")
        assert await page.text_content('[data-testid="table-context"]') == "Masa12"
        assert await page.is_visible('[data-testid="menu-error"]')
        assert "Menü bağlantısı kurulamadı" in (await page.text_content('[data-testid="menu-error"]'))
        assert await page.is_visible('[data-testid="demo-mode-notice"]')
        print("PASS: context preserved and Supabase fallback has Turkish error")
        await page.locator('[data-testid="add-to-cart-demo-2"]').scroll_into_view_if_needed()
        await page.click('[data-testid="add-to-cart-demo-2"]')
        await page.click('[data-testid="cart-summary-button"]')
        button = page.locator('[data-testid="confirm-order-button"]')
        assert await button.is_disabled()
        assert await button.text_content() == "Test verisi bekleniyor"
        print("PASS: demo fallback checkout is safely disabled")
        await page.screenshot(path="/app/test_reports/ui/iteration_2_context/automation_output/20261215_070520_5ed4cbf3b21b/desktop.jpeg", type="jpeg", quality=40, full_page=False)
    except AssertionError as e:
        print(f"FINDING: assertion failed: {e}")
    except Exception as e:
        print(f"FINDING: context flow error: {e}")
        raise
