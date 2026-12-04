# DLC Picking Control — Odoo 18

## Configuration
- Inventory > Configuration > Settings > Traceability: global expired-lot blocking, enabled by default.
- Inventory > Configuration > Operation Types: each type has its own checkbox, enabled by default. Disable it to exempt that type when global blocking is enabled.
- Inventory > Configuration > Locations: mark quarantine destinations explicitly.

## Rules
Global OFF: no custom blocking, regardless of operation type. Global ON + operation type ON: block expired-lot withdrawals. Global ON + operation type OFF: allow under custom rule (standard Odoo warnings still apply).

The server check runs in stock.move.line._action_done(), including Barcode operations that use normal stock validation. It blocks when expiration_date is today or earlier. Incoming stock, scrap/inventory adjustments, and transfers to explicitly marked quarantine are exempt. Stock movements without an operation type are controlled by the global setting.

## Upgrade from atlas_dlc_picking_guard
The technical module name and fields have changed. Do not install both addons simultaneously. Back up the database and plan a controlled migration: copy the old global configuration value and quarantine flags to the new fields, uninstall the old addon only after reviewing its effects, and then install this addon. Existing operation types default to True on new field creation; verify on the target database. The new setting does not retroactively turn off operation types when global is disabled.

## Validation checklist
1. Verify Settings XML view matches the installed Odoo 18 stock Traceability block. If installation reports a missing xpath target, inspect the parent view and adjust the anchor.
2. Global ON/type ON: expired lot blocked in Barcode and backend even if standard wizard Continue is chosen.
3. Global ON/type OFF: custom block skipped; standard expiry warning remains.
4. Global OFF/type ON: custom block skipped.
5. Test reception, returns, quarantine, scrap, partial picking, backorder, manufacturing and stock moves without operation type.
6. Test lot expiry equal to today, past, future and absent.

Not tested on an Odoo 18 Enterprise runtime. Review any other custom stock overrides and deploy to staging first.
