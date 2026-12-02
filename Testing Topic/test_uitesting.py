from playwright.sync_api import Page, expect


def test_practice(page:Page):
    page.goto('https://testautomationpractice.blogspot.com/p/playwrightpractice.html')
    '''page.get_by_role('button', name='Primary Action').click()#
    page.get_by_text('Submit Form').click()
    page.get_by_label('Your Age:').fill('30')
    expect(page.get_by_alt_text('logo image')).to_be_visible()
    page.get_by_title('Home page link').click()
    drpdn=page.locator('#comboBox').click()
    page.keyboard.type('Item 14')'''
    slider=page.locator('#slider-range')
    box=slider.bounding_box()
    a=box['x']+box['width']/2
    b=box['y']+box['height']/2
    page.mouse.move(a,b)
    page.mouse.down()
    page.mouse.move(
        a+750,
        b,
        steps=500
    )
    page.wait_for_timeout(3000)
