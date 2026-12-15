async def run_test(page, output_dir, page_url):
    import json

    try:
        await page.set_viewport_size({"width": 390, "height": 844})
        await page.wait_for_load_state("networkidle")
        await page.wait_for_timeout(2500)
        print("loaded url:", page.url)
        assert await page.locator('[data-testid="menu-title"]').is_visible()
        print("PASS: menu loaded")
        table = await page.locator('[data-testid="table-context"]').inner_text()
        print("table context:", table)
        assert "12" in table
        print("PASS: table context shows URL table")
        notice = await page.locator('[data-testid="demo-mode-notice"]').count()
        err = await page.locator('[data-testid="menu-error"]').count()
        print("fallback notice count:", notice, "error count:", err)
        assert notice == 1
        print("PASS: Supabase fallback notice visible")

        starters = page.locator('[data-testid^="menu-item-"]')
        initial_count = await page.locator('.menu-item').count()
        print("initial menu cards:", initial_count)
        assert initial_count == 4
        await page.locator('[data-testid="category-starters"]').scroll_into_view_if_needed()
        await page.locator('[data-testid="category-starters"]').click()
        await page.wait_for_timeout(300)
        filtered_count = await page.locator('.menu-item').count()
        print("filtered starter cards:", filtered_count)
        assert filtered_count == 1
        print("PASS: category filter")

        await page.locator('[data-testid="add-to-cart-demo-1"]').scroll_into_view_if_needed()
        await page.locator('[data-testid="add-to-cart-demo-1"]').click()
        await page.locator('[data-testid="add-to-cart-demo-1"]').click()
        await page.wait_for_timeout(200)
        assert await page.locator('[data-testid="cart-summary-button"]').is_visible()
        print("PASS: add item and fixed cart summary")
        summary = await page.locator('[data-testid="cart-summary-button"]').inner_text()
        print("cart summary:", summary)
        assert "370" in summary and "2" in summary

        await page.locator('[data-testid="cart-summary-button"]').scroll_into_view_if_needed()
        await page.locator('[data-testid="cart-summary-button"]').click()
        await page.wait_for_timeout(300)
        assert await page.locator('[data-testid="cart-drawer"]').is_visible()
        print("PASS: cart drawer opens")
        assert await page.locator('[data-testid="quantity-demo-1"]').inner_text() == "2"
        await page.locator('[data-testid="decrease-quantity-demo-1"]').click()
        assert await page.locator('[data-testid="quantity-demo-1"]').inner_text() == "1"
        assert "185" in await page.locator('[data-testid="cart-total"]').inner_text()
        print("PASS: quantity decrement and total recalculation")
        confirm = page.locator('[data-testid="confirm-order-button"]')
        assert await confirm.is_disabled()
        assert "Test verisi" in await confirm.inner_text()
        print("PASS: demo order correctly disabled")
        await page.locator('[data-testid="close-cart-button"]').click()
        assert not await page.locator('[data-testid="cart-drawer"]').is_visible()
        print("PASS: close drawer")

        await page.screenshot(path="/app/test_reports/ui/automation_output/20261215_070238_d29726198003/mobile-menu.jpeg", type="jpeg", quality=40, full_page=False)
        await page.set_viewport_size({"width": 1920, "height": 1080})
        await page.wait_for_timeout(300)
        body_width = await page.evaluate("document.body.scrollWidth")
        viewport_width = await page.evaluate("window.innerWidth")
        print("desktop body/viewport widths:", body_width, viewport_width)
        assert body_width <= viewport_width + 1
        print("PASS: no horizontal desktop overflow")

        error_text = await page.evaluate("""() => { const errorElements = Array.from(document.querySelectorAll('.error, [class*=' + '"error"' + '], [id*=' + '"error"' + ']')); return errorElements.map(el => el.textContent).join(', '); }""")
        print("page errors:", error_text or "none")
        print("UI TEST RESULT: PASS")
    except AssertionError as e:
        print("FINDING:", str(e))
    except Exception as e:
        print("SCRIPT ERROR:", str(e))
        raise
