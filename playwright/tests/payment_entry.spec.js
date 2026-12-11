import { test, expect } from "../support";

const BANK_CASH_ACCOUNT =
	"/api/method/erpnext.accounts.doctype.sales_invoice.sales_invoice.get_bank_cash_account";

test.describe("Payment Entry", () => {
	let data;

	test.beforeAll(async ({ admin }) => {
		const response = await admin.call("landa.tests.ui_test_helpers.create_payment_entry_data");
		data = response.message;
	});

	test("regional organization user pays a sales invoice by bank transfer", async ({
		desk,
		page,
	}) => {
		await desk.login(data.accounts_user);
		await page.goto(`/app/sales-invoice/${data.sales_invoice}`);
		await expect(page.locator("body")).toHaveAttribute(
			"data-route",
			`Form/Sales Invoice/${data.sales_invoice}`,
		);

		await page
			.locator(".page-head:visible .inner-group-button", { hasText: "Create" })
			.click();
		await desk.click_menu_item("Payment");
		await expect(page.locator("body")).toHaveAttribute(
			"data-route",
			/^Form\/Payment Entry\/new-payment-entry-/,
		);
		await expect(desk.get_field("party", "Link")).toHaveValue(data.customer);

		// The mode of payment has an account for each regional organization. The user can
		// access only the company of the own regional organization.
		const bank_cash_account = page.waitForResponse((response) =>
			response.url().endsWith(BANK_CASH_ACCOUNT),
		);
		await desk.fill_field("mode_of_payment", data.mode_of_payment, "Link");
		expect((await bank_cash_account).status()).toBe(200);
		// LANDA hides the account fields.
		await expect.poll(() => page.evaluate(() => cur_frm.doc.paid_to)).toBe(data.bank_account);

		const response = await desk.save();
		expect(response.status(), await response.text()).toBe(200);
	});
});
