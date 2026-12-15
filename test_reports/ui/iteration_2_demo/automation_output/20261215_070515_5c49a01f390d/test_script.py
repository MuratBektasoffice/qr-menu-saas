async def run_test(page, output_dir, page_url):
    import time

    try:
        await page.set_viewport_size({"width": 390, "height": 844})
        await page.goto("https://menu-siparis.preview.emergentagent.com", wait_until="domcontentloaded")
        await page.wait_for_selector('[data-testid="menu-title"]', timeout=10000)
        print("PASS: demo menu loads")
        assert await page.is_visible('[data-testid="demo-mode-notice"]')
        assert await page.text_content('[data-testid="table-context"]') == "MasaDemo"
        print("PASS: missing context uses demo mode and Demo table")
        await page.locator('[data-testid="add-to-cart-demo-1"]').scroll_into_view_if_needed()
        await page.click('[data-testid="add-to-cart-demo-1"]')
        await page.wait_for_selector('[data-testid="cart-summary-button"]')
        print("PASS: item added and fixed cart summary shown")
        await page.click('[data-testid="cart-summary-button"]')
        await page.wait_for_selector('[data-testid="cart-drawer"]')
        assert await page.text_content('[data-testid="quantity-demo-1"]') == "1"
        print("PASS: cart drawer opens with quantity 1")
        await page.click('[data-testid="increase-quantity-demo-1"]')
        assert await page.text_content('[data-testid="quantity-demo-1"]') == "2"
        print("PASS: quantity increases")
        await page.click('[data-testid="decrease-quantity-demo-1"]')
        assert await page.text_content('[data-testid="quantity-demo-1"]') == "1"
        await page.click('[data-testid="close-cart-button"]')
        print("PASS: quantity decreases and drawer closes")
        await page.click('[data-testid="category-mains"]')
        assert await page.is_visible('[data-testid="menu-item-demo-2"]')
        assert not await page.is_visible('[data-testid="menu-item-demo-1"]')
        print("PASS: category filtering works")
        await page.screenshot(path="/app/test_reports/ui/iteration_2_demo/automation_output/20261215_070515_5c49a01f390d/mobile.jpeg", type="jpeg", quality=40, full_page=False)
    except AssertionError as e:
        print(f"FINDING: assertion failed: {e}")
    except Exception as e:
        print(f"FINDING: demo flow error: {e}")
        raise
