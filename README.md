# GWT Custom

ERPNext assignment: Wholesale Distribution Management System
Company: Global Wholesale Traders

## What I did

I set up the full business flow in ERPNext (company, items, customers, suppliers, purchase, sales, stock, accounts, returns, users and permissions) and made a custom app for the development part.

## Custom development (in this repo)

- Custom field "Minimum Stock Level" on Item
- Client script: shows a warning when stock is below minimum level (`public/js/item.js`)
- Sales Order cannot be submitted if customer crosses credit limit (`wholesale_distribution/credit_limit.py`)
- Workflow for Purchase Order approval (`wholesale_distribution/setup.py`)
- Notification when a Sales Invoice is submitted (`wholesale_distribution/setup.py`)
- Custom report: Customer Wise Sales (`wholesale_distribution/report/customer_wise_sales`)
- API to get item stock warehouse wise (`wholesale_distribution/api.py`)

## How to install

```
bench get-app https://github.com/Rishabh-NestorBird/gwt_custom.git --branch main
bench --site <site> install-app gwt_custom
bench --site <site> migrate
bench --site <site> execute gwt_custom.wholesale_distribution.setup.run
```

