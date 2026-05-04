from app.services.erp_session import erp_session


class ERPService:

    @staticmethod
    def get_sales_summary(period: str):
        response = erp_session.get(
            "/api/resource/Sales Order",
            # params={"period": period}
        )
        print("ERP API Response:", response.status_code)
        return response.json()