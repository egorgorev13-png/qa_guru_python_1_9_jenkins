import allure
from selene import have, by, command


@allure.title("Successful fill form")
def test_successful(setup_browser):
    browser = setup_browser
    first_name = "Alex"
    last_name = "Egorov"

    with allure.step("Open registrations form"):
        browser.open("https://demoqa.com/automation-practice-form")

        # БЕЗОПАСНОЕ УДАЛЕНИЕ: тест не упадет, если элементов нет на странице
        browser.driver.execute_script('''
            document.querySelectorAll("#fixedban, footer, #adplus-anchor").forEach(el => el.remove())
        ''')

    with allure.step("Fill form"):
        browser.element("#firstName").set_value(first_name)
        browser.element("#lastName").set_value(last_name)
        browser.element("#userEmail").set_value("alex@egorov.com")

        # Выбираем пол
        browser.element("#genterWrapper").element(by.text("Other")).click()

        browser.element("#userNumber").set_value("1231231230")

        # Предметы
        browser.element("#subjectsInput").type("Maths").press_enter()

        # Хобби
        browser.element("#hobbiesWrapper").element(by.text("Sports")).click()

        browser.element("#currentAddress").set_value("Some street 1")

        # Выбор штата и города (через прокрутку, чтобы элементы были видны)
        browser.element("#state").perform(command.js.scroll_into_view).click()
        browser.element("#stateCity-wrapper").element(by.text("NCR")).click()

        browser.element("#city").click()
        browser.element("#stateCity-wrapper").element(by.text("Delhi")).click()