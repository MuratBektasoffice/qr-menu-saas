async def run_test(page, output_dir, page_url):
    try:
        await page.set_viewport_size({"width":1920,"height":1080})
        await page.wait_for_load_state("domcontentloaded")
        await page.wait_for_timeout(1200)
        body_width = await page.evaluate("document.body.scrollWidth")
        viewport_width = await page.evaluate("window.innerWidth")
        print("desktop widths:", body_width, viewport_width)
        assert body_width <= viewport_width
        print("PASS: desktop no horizontal overflow")
        missing = await page.evaluate("""() => Array.from(document.querySelectorAll('button, a, input, select, textarea')).filter(el => !el.dataset.testid).map(el => el.outerHTML.slice(0,120))""")
        print("interactive elements without data-testid:", len(missing))
        assert len(missing) == 0
        print("PASS: interactive test hooks present")
    except AssertionError as e:
        print("FINDING:", str(e))
    except Exception as e:
        print("SCRIPT ERROR:", str(e))
        raise
