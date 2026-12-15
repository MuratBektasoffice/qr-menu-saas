async def run_test(page, output_dir, page_url):
    import re
    try:
        await page.set_viewport_size({"width": 390, "height": 844})
        await page.goto('https://menu-siparis.preview.emergentagent.com', wait_until='domcontentloaded')
        await page.wait_for_selector('[data-testid="menu-title"]', timeout=10000)
        assert await page.locator('[data-testid="table-context"]').inner_text() == 'Masa\nDemo'
        assert await page.locator('[data-testid="demo-mode-notice"]').is_visible()
        assert await page.locator('[data-testid="menu-item-demo-1"]').is_visible()
        print('PASS: demo menu loads with Demo table context')

        await page.locator('[data-testid="category-mains"]').click()
        assert await page.locator('[data-testid="menu-item-demo-2"]').is_visible()
        assert not await page.locator('[data-testid="menu-item-demo-1"]').is_visible()
        print('PASS: category filtering works')

        await page.locator('[data-testid="add-to-cart-demo-2"]').click()
        await page.locator('[data-testid="cart-summary-button"]').click()
        await page.wait_for_selector('[data-testid="cart-drawer"]')
        assert await page.locator('[data-testid="quantity-demo-2"]').inner_text() == '1'
        assert '420' in await page.locator('[data-testid="cart-total"]').inner_text()
        await page.locator('[data-testid="increase-quantity-demo-2"]').click()
        assert await page.locator('[data-testid="quantity-demo-2"]').inner_text() == '2'
        assert '840' in await page.locator('[data-testid="cart-total"]').inner_text()
        await page.locator('[data-testid="decrease-quantity-demo-2"]').click()
        assert await page.locator('[data-testid="quantity-demo-2"]').inner_text() == '1'
        await page.locator('[data-testid="close-cart-button"]').click()
        print('PASS: add-to-cart, drawer, quantity, and total work')

        await page.goto('https://menu-siparis.preview.emergentagent.com/?b=missing-business&t=12', wait_until='domcontentloaded')
        await page.wait_for_selector('[data-testid="table-context"]', timeout=5000)
        assert '12' in await page.locator('[data-testid="table-context"]').inner_text()
        await page.wait_for_selector('[data-testid="demo-mode-notice"]', timeout=10000)
        assert await page.locator('[data-testid="menu-error"]').is_visible()
        assert 'Menü bağlantısı kurulamadı' in await page.locator('[data-testid="menu-error"]').inner_text()
        assert await page.locator('[data-testid="confirm-order-button"]').count() == 0
        print('PASS: URL table context and bounded Turkish fallback work')

        errors = await page.evaluate("""() => Array.from(document.querySelectorAll('.error, [class*="error"], [id*="error"]')).map(el => el.textContent).join(', ')""")
        print('ERROR_SCAN:', errors or 'none')
        print('ALL LIVE UI TESTS PASSED')
    except AssertionError as e:
        print(f'FINDING: assertion failed: {e}')
    except Exception as e:
        print(f'FINDING: test execution failed: {e}')
        raise
