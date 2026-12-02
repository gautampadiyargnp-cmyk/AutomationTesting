import os

from playwright.sync_api import Page, expect


'''def test_testing(page:Page):
    page.goto("https://automationexercise.com/")
    page.get_by_role("link",name=" Signup / Login").click()
    page.locator('//input[@data-qa="login-email"]').fill("python98@gmail.com")
    page.locator('//input[@data-qa="login-password"]').fill("Selenium@2026")
    page.get_by_role("button",name="Login").click()
    page.get_by_role('link',name=' Products').click()
    page.locator('(//a[@style="color: brown;"])[1]').click()
    page.get_by_role('button',name=' Add to cart ').click()
    page.locator('(//a[@href="/view_cart"])[2]').click()
    page.locator('//a[@class="btn btn-default check_out"]').click()
    page.get_by_role("link",name='Place Order').click()
    page.locator('//input[@name="name_on_card"]').fill('ggg')
    page.locator('//input[@name="card_number"]').fill('1234')
    page.locator('//input[@name="cvc"]').fill('311')
    page.locator('//input[@class="form-control card-expiry-month"]').fill('12')
    page.locator('//input[@name="expiry_year"]').fill('28')
    page.get_by_role('button',name='Pay and Confirm Order').click()
    expect(page.get_by_text('Congratulations! Your order has been confirmed!')).to_be_visible()
    page.wait_for_timeout(6000)

def test_iframe(page:Page):
    page.goto('https://demo.automationtesting.in/Frames.html')
    iframe=page.frame_locator("#singleframe")
    iframe.locator('(//input[@type="text"])[1]').fill('Gautam')
    page.wait_for_timeout(6000)

def test_dialogbox(page:Page):
    page.goto('https://demo.automationtesting.in/Alerts.html')
    def alert(dialog):
        print(dialog.message)
        dialog.accept()
        ##dialog.dismiss()##
    page.on("dialog",alert)
    page.get_by_role('button',name='click the button to display an  alert box:').click()
    page.get_by_role('link', name='Alert with OK & Cancel').click()
    page.get_by_role('button', name='click the button to display a confirm box ').click()
    print(page.locator('#demo').inner_text())

def test_dropdn(page:Page):
    page.goto('https://practice.expandtesting.com/dropdown')
    dropdn=page.locator('#dropdown')
    option=dropdn.locator('option')
    expect(option).to_have_count(3)
    expected_data=[
        ('0','Please select an option'),
        ('1','Option 1'),
        ('2','Option 2')
    ]
    for i in range (len(expected_data)):
        expect(option.nth(i)).to_have_text(expected_data[i][1])
        dropdn.select_option(index=1)


def test_tabhandle(page:Page):
    page.goto('https://www.hyrtutorials.com/p/window-handles-practice.html')
    with page.expect_popup() as new_tab:
        page.get_by_role('button',name='Open New Tab').click()
    tab1=new_tab.value
    tab1.wait_for_load_state()
    expect(tab1).to_have_url('https://www.hyrtutorials.com/p/alertsdemo.html')
    print("url",tab1.url)
    page.bring_to_front()
    expect(page.locator('#Header1_headerimg')).to_be_visible()
    page.get_by_role('link',name='Tech News').click()
    page.wait_for_timeout(5000)
    page.screenshot(path="shot.png")

def test_calender(page:Page):
    year='2026'
    page.goto('https://www.tutorialspoint.com/selenium/practice/date-picker.php')
    page.locator('#datetimepicker1').click()
    page.locator('(//select[@class="flatpickr-monthDropdown-months"])[1]').click()
    page.keyboard.type("May")
    page.locator('(// span[@class ="flatpickr-day"])[1]').click()
    page.locator('(//input[@class="numInput cur-year"])[1]').fill(year)
    page.wait_for_timeout(5000)

def test_slider(page:Page):
    page.goto('https://demo.automationtesting.in/Slider.html')
    slider=page.locator('#slider')
    box=slider.bounding_box()
    start=box["x"]+box["width"]/2
    end=box['y']+box["height"]/2
    page.mouse.move(start,end)
    page.mouse.down()
    page.mouse.move(
        start+200,
        end,
        steps=5
    )
    page.mouse.up()
    page.wait_for_timeout(3000)'''

def test_filedn(page:Page):
    page.goto('https://demo.automationtesting.in/FileDownload.html')
    with page.expect_download() as file:
        page.get_by_role('link',name='Download').click()
    donld=file.value
    path=os.path.join(os.getcwd(),donld.suggested_filename)
    donld.save_as(path)









