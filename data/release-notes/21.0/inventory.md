---
version: "21.0"
app: "Inventory"
app_slug: "inventory"
source_url: "https://www.odoo.com/odoo-20-1-release-notes#table_of_content_heading_1_17"
item_count: 11
---

# Inventory — Odoo 21.0

## Batches Gantt view

A Gantt view is now available for batches (even without transport management) to help plan batches and organize waves.

## Default putaway rules

A new default putaway rule automatically assigns products to the last used storage location if no putaway rule has been configured for the product.

## Delivery status on sales orders

A sales order now has a "Cancelled" delivery status if all of its planned deliveries are cancelled.

## Delivery views

Delivery providers and methods views have been updated; "Fixed Price" and "Based on Rules" delivery methods have been consolidated.

## Expiration dates on invoices

Expiration dates of lots or serial numbers can be displayed on customer invoices.

## Hierarchical views of locations

Visualize locations using the new indented list view or tree-based hierarchy view to get a clear overview of warehouse organization.

## Inventory adjustment imports

To simplify inventory adjustments, the import template now includes both in-stock and out-of-stock products, and new lots and packages can be created during the import.

## Planned transfers

The "Relocate" action in the "Physical Inventory" view now also allows the creation of transfer requests as well as immediate transfers, allowing transfers to be planned or assigned.

## Reordering rule snooze

When snoozing a reordering rule, it is now possible to add a "Reason." The reason and the scheduled end date can be consulted at any time, and reordering rules can be unsnoozed before the scheduled end date.

## Shipping weight and volume

For transfers, the weight of a package itself is added to the weight of the products to calculate the estimated shipping weight. The shipping volume is now also shown on a package.

## Sublocations

Sublocation creation and visibility have been improved.
