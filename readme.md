# Ecommerce Website

This README covers only the changes added today.

## What Was Added

- Session-based cart system
- Add-to-cart button with AJAX
- Live cart count in the navbar
- Bootstrap toast popup after adding a product
- Cart page with item totals and grand total
- Product image fallback handling
- Project routing and PostgreSQL connection setup

## File-by-File Changes

- `cart/models.py`
  - Added `CartItem` to store `session_key`, `product`, `quantity`, and `created_at`.

- `cart/views.py`
  - Added `cart_page()` to show cart items and total.
  - Added `add_to_cart()` to create or update cart items.
  - Added JSON response support for AJAX requests.

- `cart/urls.py`
  - Added routes for the cart page and add-to-cart action.

- `cart/context_processors.py`
  - Added `cart_count` so the navbar can show the current total quantity.

- `cart/static/cart/js/cart.js`
  - Added fetch-based form submission.
  - Updates the cart badge without reloading the page.
  - Shows a success or error toast message.

- `cart/templates/cart/cart.html`
  - Added the cart view page with product names, quantities, line totals, and total amount.

- `templates/base.html`
  - Added the cart badge in the navbar.
  - Added the Bootstrap toast container.
  - Included the cart JavaScript file.

- `products/views.py`
  - Added fallback images for products that do not have an uploaded image.

- `products/templates/products/products.html`
  - Added product cards with an `Add to Cart` form for each item.

- `ecommerce_website_inside/settings.py`
  - Registered the new `cart` app.
  - Added the `cart_count` context processor.
  - Configured static and media settings.
  - Connected the project to PostgreSQL.

- `ecommerce_website_inside/urls.py`
  - Included URL routes for `products`, `accounts`, `cart`, and `home`.

## Current Flow

1. Open the products page.
2. Click `Add to Cart`.
3. The item is added using AJAX.
4. The navbar count updates instantly.
5. A toast message confirms the action.
6. Open the cart page to view the selected items and total.
