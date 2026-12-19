---
version: "21.0"
app: "Localizations"
app_slug: "localizations"
source_url: "https://www.odoo.com/odoo-20-1-release-notes#table_of_content_heading_1_5"
item_count: 35
---

# Localizations — Odoo 21.0

## Argentina 🇦🇷

**Accounting:**

- ARCA desynchronization issues are now automatically resolved by recovering missing CAE data for matching invoices or guiding users to the correct draft, preventing blockages caused by sequence errors.
- Exchange differences on customer invoices can now be converted into linked debit or credit notes directly from the invoice or in batch from the list view.
- Partner data enrichment in Argentina now fetches official ARCA information via CUIT.

**eCommerce:** A new "Final Consumer Max Amount" setting requires eCommerce customers to enter their DNI at checkout when the order exceeds the set amount. The "ARCA Responsibility" now defaults to "Consumidor Final."

**Inventory:** ARBA's Digital Delivery Note (Remito Digital / COT) has been integrated; it is now possible to generate and store transport authorization codes on delivery orders, covering Buenos Aires, Mendoza, Santa Fe, and CABA.

## Australia 🇦🇺

**Payroll:**

- Configure how casual loading interacts with overtime and penalty rates on work entry types using cumulative, compounded, or substitution calculation methods.
- Display annual, personal/carer's, and long service leave balances on employee payslips.
- Monitor upcoming and overdue Payday Super report submissions directly from the Payroll dashboard and receive automated deadline reminders.

## Bahrain 🇧🇭

**Accounting:**

- Invoices and receipts issued by VAT-registered companies are titled "Tax Invoice" when the customer has a VAT number and "Simplified Tax Invoice" when the customer does not, in line with Bahrain's VAT regulations. When the seller is not VAT-registered, a standard default invoice is issued regardless of the customer's VAT status (available from 19.0).
- Taxes on invoices are always rounded globally to comply with Bahrain's VAT requirement to round only the invoice total; the rounding method can no longer be changed.
- Invoices issued in a currency other than the Bahraini dinar (BHD) display the exchange rate used, along with the tax and total amounts converted to BHD, as required by Bahrain's VAT regulations (available from 17.0).
- The Central Bank of Bahrain has been added as a currency exchange rate provider, so foreign-currency invoices can be converted to BHD using official exchange rates, as required by Bahrain's VAT law (available from 19.0).

**Point of Sale:** Invoices and receipts issued by VAT-registered companies are titled "Tax Invoice" when the customer has a VAT number and "Simplified Tax Invoice" when the customer does not, in line with Bahrain's VAT regulations. When the seller is not VAT-registered, a standard default invoice is issued regardless of the customer's VAT status (available from 19.0).

## Belgium 🇧🇪

**Payroll:**

- Create a pay run without worked days using the "Complementary pay" option to, for example, pay eco-vouchers only.
- When making changes to contract-related fields for an employee who already has paid payslips, choose to update the current version of the contract or to create a new one.
- Commuting allowances can now be paid monthly per day travelled, i.e., public transport reimbursed per day travelled or bike/carpooling allowance paid per recorded bike/carpooling day.
- Employees have a single tax-exempt limit for all commuting-related reimbursements, and any reimbursements paid in addition to the mobility budget are taxed.
- New benefits are available, including pension savings, canteen meals as a benefit in kind, non-periodic reclassified rent for company directors, the expatriate tax regime (RSII/BBIB and RSICI/BBIO), and sport/culture vouchers.
- From the "Company data" view, a new "Search Online" feature allows the company's ONSS/RSZ/LSS data to be autofilled from WIDE and its establishment units from the BCE/KBO/ZDU.
- Joint Committee 335 is now supported, with its sector rules such as the minimum wage.
- Withholding tax now supports the 274.57 exemption for immovable works in teams and the 2027 correction factor.
- The eligibility, start date, and number of days of European time off are now checked on allocations and requests.
- Birth/co-parent leave is now requested once and automatically split into employer days and health insurance days on approval.
- Daily Dimona registrations are now supported for Horeca employers with a registered cash system.
- Track students' working hours against their yearly quota of 650 hours based on their attendance, with a warning for surpassing 8 hours a day or 40 hours a week.
- The C4 form is now generated pre-filled with the data from the last payslips and the DmfA, including the public holidays still to be paid, and sent for signature with the Sign app.
- DRS/ASR/MSR declarations are now: followed from a dashboard; checked before they are sent, modified, or cancelled automatically when their source changes; and updated with the ONSS/RSZ/LSS answer.
- When employees request a generic sick or work accident leave, the correct Belgian time off type is automatically set on validation.
- Work-study, dual learning, industrial apprenticeship, professional immersion (CIP/BIS/BEV), and business manager training contracts are now supported, with their specific rules and warnings.
- Flexi-jobs are open to all joint committees (except for sectors that opt out).
- The DmfA, the 274.XX, the individual accounts, and the eco-vouchers are now prepared from the declaration preview, which shows what remains to be declared or ordered; filing the 274.XX creates the journal entry of the capped exemptions.
- The salary configurator can now compute and save the salary sacrifice from the chosen benefits, and it is possible to set a company maximum for the sacrifice. Part of the 13th month can also be used to fund benefits.
- Transition internships and PFI/FPI, IBO, and Stage First programs now each have their own employee sub-type, Dimona category, and premium rules. Suspended and integration internships are supported.
- Base the work time of an employee on Attendances or Planning. Attendances stay as recorded and show their overtime, while automatic rules add the resulting time off. Break rules apply a minimum break to long attendances.

## Brazil 🇧🇷

**General:** Brazilian Portuguese labels have been improved for fiscal positions, operation types, activity sectors, and accounts to match official Brazilian tax terminology (available from 19.0).

**Accounting:**

- AvaTax Brazil is now free of charge for Odoo users and does not require the purchase of IAP credits (available for all versions).
- The Avalara integration has been updated to send the original NF-e access key at the line level for return invoices to comply with SEFAZ NT 2025.002 (available from 18.0).

**eCommerce:** Brazilian customers are now always asked to enter their CPF at checkout, even when "Company Details" are disabled. The CPF becomes optional when a CNPJ is entered as the Tax ID.

## Canada 🇨🇦

**Accounting:** ISO 20022 payment files are now supported for Canadian companies. This enables compliant cross-border payments from Canada to the United States, specifically for Scotiabank.

## Chile 🇨🇱

**Accounting:**

- The Electronic Third Party Service Receipt document type is now available when selecting the SII document type on vendor bills.
- The XML reader now supports Electronic Fee Slips that are imported by fetchmail or uploaded manually, creating vendor bills using the extracted data.
- SII Resolution 144 is now supported, with the required fields added to the delivery guide (guía de despacho), including departure/arrival dates, transport company details, and driver information (available from 18.0).

**Point of Sale:** Support has been added for Document Type 48 (electronic payment vouchers) in Point of Sale to prevent duplicate electronic ticket generation and ensure accurate VAT reporting.

## Colombia 🇨🇴

**Accounting:** The EDI XML reader now supports the latest UBL standards and enriches vendor contact details to better prevent duplicates.

**Point of Sale:**

- The demo data for electronic invoicing via Point of Sale has been updated to facilitate testing.
- Generate XML files of invoices that include global discounts and loyalty features applied as negative lines.

## Costa Rica 🇨🇷

**Accounting:** The base localization package has been added, including a localized chart of accounts, taxes, document types, fiscal positions, and identification types, as well as default configurations and the Ubicación v4.4 address model.

## Dominican Republic 🇩🇴

**Accounting:** Electronic Purchase Voucher and Minor Expenses XML generation and submission to DGII via Infile are now supported.

## Ecuador 🇪🇨

**Accounting:**

- The license plate field is now included in the e-invoice XML and PDF to comply with Ecuador's SRI Resolution NAC-DGERCGC26-00000024, which requires commercial land transportation operators (excluding taxis) to include the vehicle's license plate on their electronic invoices.
- A new wizard, available from the payment button, makes creating withholdings simpler.
- Code mapping for ICE Plastic Bag taxes has been improved with a dedicated ICE code field, and the VAT calculation sequence has been updated to apply on the base amount plus the ICE tax amount.
- Electronic invoices can now be sent directly to the SRI, simplifying the EDI submission workflow.

**eCommerce:** A new "Final Consumer Max Amount" setting requires customers to enter their Cédula at checkout when the order exceeds the set amount. Below this amount, the ID is optional, and the invoice is issued to the SRI as Consumidor Final.

## Egypt 🇪🇬

**Accounting:**

- Activate Egyptian Tax Authority (ETA) e-invoicing and ETA e-receipts from the Accounting Dashboard (available from 20.0).
- Invoices, credit notes, and debit notes issued to customers based outside Egypt are submitted to the ETA as export documents, in line with ETA requirements (available from 19.0).

**Attendances:** Identify late attendance and apply salary deductions accordingly.

## Georgia 🇬🇪

**Payroll:** The base payroll localization has been added, including basic allowances and deductions, working schedules, PIT and pension contribution calculations, severance pay calculations, leave setup, and accounting mapping (available from 20.0).

## Guatemala 🇬🇹

**Accounting:**

- Support has been added for Guatemala's 0.5% Press Stamp Tax on customer invoices and vendor bills, including the correct accounting and electronic invoicing treatment.
- Automatically calculate ISR and VAT withholdings on vendor bills based on the applicable Guatemalan tax regimes.
- Support has been added for SAT resolution details in Guatemala FEL XML to ensure compliance with SAT validation rules.

## Hong Kong 🇭🇰

**Payroll:** The Citibank (CitiDirect GDFF) autopay file is now supported for both salary credits and FPS payments (available from 19.0).

## India 🇮🇳

**Accounting:**

- Master and transactional data can now be migrated directly from Tally into Odoo (available from 20.0).
- Separate TDS and TCS credit reports have been introduced, aligned with the Income-tax Act, 2025, to simplify the tracking of tax credits and reconciliation with Form 26AS and the Annual Information Statement (AIS).

**Inventory:** Extend the validity of an existing E-Way Bill directly from Odoo when goods cannot be delivered within the original validity period.

**Payroll:**

- Generate an appointment letter from the Employee form that can be used for banking, employment verification, and other official purposes as proof of employment and confirmation of the employee's current employment status.
- Employer EDLI contributions and admin charges can now be included in the CTC.

## Indonesia 🇮🇩

**Accounting:** Real-time QRIS payment status updates are now supported via webhooks.

## Japan 🇯🇵

**Accounting:** Document layouts have been improved to respect local business practices.

## Laos 🇱🇦

**Accounting:** The base localization package has been added, including a localized chart of accounts, taxes, and a VAT report (available from 20.0).

## Lebanon 🇱🇧

**Payroll:** The base payroll localization package has been added, including basic allowances and deductions, working schedules, PIT and NSSF calculations, severance pay calculations, leave setup, and accounting mapping (available from 20.0).

## Luxembourg 🇱🇺

**Payroll:** The following SECUline reports are now exported: DECSAL, DECMAL, DECAFF, DEMMAT, DEMPEN.

## Mexico 🇲🇽

**Accounting:**

- The "Colony" field is now available on contact forms, website forms, and PDF reports.
- The "CFDI status" now lists cancellations that are in progress and that have been rejected. Additionally, the "EFOS Status" of a vendor is now displayed on a vendor bill.

**Payroll:** The CFDI now indicates whether or not an employee belongs to a union and reports the tax-exempt portion of the annual bonus separately.

## Norway 🇳🇴

**Accounting:** SAF-T has been updated to version 1.4 (available from 18.0).

## Pakistan 🇵🇰

**Accounting:** Activate FBR e-invoicing directly from the Accounting Dashboard (available from 20.0).

## Panama 🇵🇦

**Accounting:** The Panamanian localization has been updated with the required accounting and tax configurations to support legal reporting and electronic invoicing, including the submission of invoices, credit notes, and debit notes to the DGI through The Factory HKA as the authorized qualified provider (PAC).

## Peru 🇵🇪

**Accounting:**

- Support has been added for mixed-sale invoices combining regular paid items and free goods/bonuses.
- The user experience of the withholding tax flows has been improved, and support has been added for the 3% IGV withholding tax.

## Saudi Arabia 🇸🇦

**Payroll:** When correcting a payslip, choose to post the correction in the current period or the original period.

## Switzerland 🇨🇭

**Payroll:** Payslip lines now display information about how the line was computed.

## Thailand 🇹🇭

**Accounting:**

- The sales and purchase tax reports can now be exported for a single branch, supporting companies that file VAT per branch.
- The sales tax report has been reworked to show tax invoice numbers and partner details for cash-basis transactions.
- The P.P.36 report has been added, grouping foreign VAT transactions by payment date, vendor, and payment type so that each line corresponds to a single P.P.36 return to file.

## Türkiye 🇹🇷

**Accounting:**

- E-invoices can now be cancelled in Odoo after they have been cancelled through GİB (available from 18.0).
- Support has been added for uploading historical data as XML, making it easier to migrate from other systems (available from 19.0).
- Support has been added for including multiple separate notes in the official e-invoice XML (available from 20.0).
- Stamp taxes are now included in e-invoice XMLs (available from 20.0).
- The Turkish localization user experience has been improved, with clearer interfaces, simpler workflows, and more consistent interactions (available from 20.0).

**Payroll:**

- Calculate SGK incentives to reduce social insurance contribution percentages in accordance with SGK regulations.
- Generate the SGK Termination Declaration XML in accordance with SGK regulations.
- The employer cost and the total withholding tax are now shown on pay runs.

## United Arab Emirates 🇦🇪

**Accounting:**

- Send and receive Peppol e-invoices via ClearTax, an Accredited Service Provider (ASP) (available from 18.0).
- Support has been added for Peppol PINT AE and PINT AE Self-Billing (available from 18.0).

**Payroll:**

- Generate GPSSA export formats in accordance with GPSSA regulations, including Registration of an Insured, Registration of GCC Nationals, Application for End of Service (Civil), and End of Service for GCC Nationals.
- Consent signature requests are now automatically sent to employees when changes are made to their contract terms, in accordance with labor laws.
- When correcting a payslip, choose to post the correction in the current period or the original period.
- Generate the WPS refund request file from paid payslips in accordance with Central Bank regulations.

## United States 🇺🇸

**Payroll:** The W-2 report now covers all recently added US state and local taxes and includes IRS fields such as qualified overtime and tipped occupation codes(available from 18.0).

## Uruguay 🇺🇾

**Accounting:** Electronic withholdings (e-Resguardos) are now supported, enabling VAT and IRPF withholdings to be generated and sent to DGI via Uruware, with full XML/PDF handling and threshold validation.

## Uzbekistan 🇺🇿

**Payroll:** The base payroll localization package has been added, including basic allowances and deductions, working schedules, PIT and social tax calculations, severance pay calculations, and leave setup (available from 20.0).

## Vietnam 🇻🇳

**Accounting:**

- The balance sheet has been updated to automatically split trade receivables and payables balances per partner.
- Tax declaration form 01/GTGT has been updated according to Circular 89/2026/TT-BTC (available from 19.2).
- Additional fields can be included when sending e-invoices via S-Invoice by adding extra fields to the invoice using Studio.
