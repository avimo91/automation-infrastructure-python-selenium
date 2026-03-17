import allure
import pytest

from utilities.enums import Save, Direction
from workflows.mobile_flows import MobileFlows

@pytest.mark.usefixtures('init_mobile_driver')
class TestMobile:
    @allure.title('Test01: Verify mortgage repayment ')
    @allure.description('this test verifies that the mortgage repayment')
    def test_verify_repayment(self):
        MobileFlows.mortgage_flow('100000', '5', '2.5', Save.NO)
        MobileFlows.verify_mortgage_flow('1793.72')

    @allure.title('Test02: Verify saved details')
    @allure.description('this test verifies saved transaction')
    def test_saved_details(self):
        MobileFlows.mortgage_flow('5000', '8', '3', Save.YES)
        MobileFlows.swipe_screen(Direction.LEFT)
        MobileFlows.verify_rate_and_delete_transaction('3.0')