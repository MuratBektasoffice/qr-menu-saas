async def run_test(page, output_dir, page_url):
    try:
        await page.set_viewport_size({"width": 390, "height": 844})
        await page.goto("https://menu-siparis.preview.emergentagent.com", wait_until="domcontentloaded")
        await page.wait_for_selector('[data-testid="menu-title"]', timeout=10000)
        await page.wait_for_timeout(500)
        width = await page.evaluate("document.documentElement.scrollWidth")
        viewport = await page.evaluate("window.innerWidth")
        print(f"Responsive widths: viewport={viewport}, document={width}")
        if width > viewport:
            print(f"FINDING: horizontal overflow of {width-viewport}px")
        else:
            print("PASS: no horizontal overflow on mobile")
    except Exception as e:
        print(f"FINDING: responsive check error: {e}")
        raise
