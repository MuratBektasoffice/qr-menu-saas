async def run_test(page, output_dir, page_url):
    try:
        await page.set_viewport_size({"width":390,"height":844})
        await page.wait_for_load_state("domcontentloaded")
        await page.wait_for_timeout(10000)
        loading = await page.locator('[data-testid="menu-loading"]').count()
        fallback = await page.locator('[data-testid="demo-mode-notice"]').count()
        cards = await page.locator('.menu-item').count()
        print("after 10s: loading=", loading, "fallback=", fallback, "cards=", cards)
        if loading == 1:
            print("FINDING: business URL remains indefinitely on loading state")
        else:
            print("business URL resolved")
    except Exception as e:
        print("SCRIPT ERROR:", str(e))
        raise
