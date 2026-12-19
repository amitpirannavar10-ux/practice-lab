# Test Cases (50 UI + 50 API)

Types: **P** = Positive, **N** = Negative, **B** = Boundary. Base URL: `http://localhost:5001`

## UI Test Cases (Playwright)

| ID | Type | Scenario | Expected result | Playwright feature |
|---|---|---|---|---|
| UI-01 | P | Login with admin / Admin@123 | `#login-msg` shows "Welcome, admin!" | `get_by_label`, `fill`, `click` |
| UI-02 | N | Login with wrong password | "Invalid credentials" | `get_by_placeholder` |
| UI-03 | N | Login with both fields empty | "Username and password required" | `get_by_role("button")` |
| UI-04 | N | Login with only username | "Username and password required" | `fill` |
| UI-05 | N | Login with SQL injection text in username | "Invalid credentials" | `fill` |
| UI-06 | P | Password field type is `password` | attribute equals `password` | `get_attribute` |
| UI-07 | P | Tick and untick "Remember me" | checked then unchecked | `check`, `uncheck`, `is_checked` |
| UI-08 | P | Login button found by test id | button visible | `get_by_test_id` |
| UI-09 | P | Valid full registration | "Registration successful for <name>" | `fill`, `select_option`, `check` |
| UI-10 | N | Submit empty registration form | all 6 error messages shown | `locator(".error")`, `count` |
| UI-11 | B | Name with 1 character | "Name must be 2-30 characters" | `fill` |
| UI-12 | B | Name with exactly 2 characters | no name error | `to_be_empty` |
| UI-13 | B | Name with exactly 30 characters | no name error | `fill` |
| UI-14 | B | Name with 31 characters | name error shown | `fill` |
| UI-15 | N | Email without `@` | "Invalid email" | `expect().to_have_text` |
| UI-16 | N | Email without domain (`a@b`) | "Invalid email" | `fill` |
| UI-17 | P | Valid email accepted | no email error | `to_be_empty` |
| UI-18 | B | Age = 17 | "Age must be 18-60" | `fill` |
| UI-19 | B | Age = 18 | no age error | `fill` |
| UI-20 | B | Age = 60 | no age error | `fill` |
| UI-21 | B | Age = 61 | "Age must be 18-60" | `fill` |
| UI-22 | N | Age = 25.5 (decimal) | "Age must be 18-60" | `fill` |
| UI-23 | N | Age left empty | "Age must be 18-60" | `fill("")` |
| UI-24 | N | No gender selected | "Select gender" | `get_by_role("radio")` |
| UI-25 | P | Select each gender radio, only one stays checked | one radio checked | `check`, `is_checked` |
| UI-26 | N | Country left at "-- Select --" | "Select country" | `select_option` |
| UI-27 | P | Select country by label, value and index | selected value matches | `select_option(label/value/index)` |
| UI-28 | P | Multi-select Python and JavaScript | two options selected | `select_option([..])` |
| UI-29 | N | Terms not accepted | "Accept terms" | `check` |
| UI-30 | B | Type 100 chars in bio, counter shows 100/100 | counter text correct | `locator.text_content` |
| UI-31 | B | Type 101 chars in bio | only 100 kept | `input_value` |
| UI-32 | P | Set date of birth | value is `1995-05-20` | `fill` on date input |
| UI-33 | P | Reset button clears form and errors | fields empty | `click`, `to_have_value("")` |
| UI-34 | P | Click button 3 times | counter = 3 | `click(click_count=3)` or loop |
| UI-35 | P | Double click button | "Double clicked" | `dblclick` |
| UI-36 | P | Right click button | "Right clicked" | `click(button="right")` |
| UI-37 | P | Hover shows tooltip | tooltip visible | `hover`, `to_be_visible` |
| UI-38 | N | Disabled button cannot be clicked | button disabled | `to_be_disabled` |
| UI-39 | P | Enable via checkbox then click | button text "Now clicked" | `to_be_enabled` |
| UI-40 | P | Alert dialog accepted | "Alert closed" | `page.on("dialog")`, `accept` |
| UI-41 | P | Confirm dialog accepted | "Confirmed" | `dialog.accept` |
| UI-42 | N | Confirm dialog dismissed | "Cancelled" | `dialog.dismiss` |
| UI-43 | P | Prompt with text "Rahul" | "Hello, Rahul" | `dialog.accept("Rahul")` |
| UI-44 | P | Delayed element appears after ~3s | "Loaded content!" visible | auto-wait, `expect` timeout |
| UI-45 | P | Toggle box hides and shows | hidden then visible | `to_be_hidden` |
| UI-46 | P | Add a task to the table | row count 3, text present | `locator("tr")`, `filter` |
| UI-47 | N | Add empty task | "Task cannot be empty" | `click` |
| UI-48 | P | Delete first task row | row count decreases by 1 | `locator.nth`, `count` |
| UI-49 | P | Upload a file | file name displayed | `set_input_files` |
| UI-50 | P | Drag and drop, frame button, new tab, key press, slider | "Dropped!", "Frame clicked", popup title, "Key: Enter", slider value | `drag_to`, `frame_locator`, `expect_popup`, `press`, `fill` on range |

> UI-50 bundles five small checks. Split it into 5 tests if you want a cleaner count (total then becomes 54).

## API Test Cases (requests / Playwright APIRequestContext)

Get a token first with `POST /api/login`, then send `Authorization: Bearer <token>` for write calls.

| ID | Type | Method and endpoint | Scenario | Expected |
|---|---|---|---|---|
| API-01 | P | GET `/api/health` | Health check | 200, `status=ok` |
| API-02 | P | POST `/api/login` | Valid credentials | 200, `token` present |
| API-03 | N | POST `/api/login` | Wrong password | 401 |
| API-04 | N | POST `/api/login` | Unknown username | 401 |
| API-05 | N | POST `/api/login` | Empty body | 400 |
| API-06 | N | POST `/api/login` | Missing password | 400 |
| API-07 | N | POST `/api/login` | Invalid JSON string body | 400 |
| API-08 | P | GET `/api/users` | List users | 200, total 3 after reset |
| API-09 | P | GET `/api/users` | Response schema check | each item has id, name, email, age |
| API-10 | P | GET `/api/users?limit=2` | Pagination size | 2 items |
| API-11 | P | GET `/api/users?page=2&limit=2` | Second page | 1 item |
| API-12 | B | GET `/api/users?limit=1` | Minimum limit | 1 item |
| API-13 | B | GET `/api/users?limit=100` | Maximum limit | 200 |
| API-14 | B | GET `/api/users?limit=101` | Above max | 400 |
| API-15 | B | GET `/api/users?limit=0` | Below min | 400 |
| API-16 | B | GET `/api/users?page=0` | Invalid page | 400 |
| API-17 | N | GET `/api/users?page=abc` | Non-numeric | 400 |
| API-18 | P | GET `/api/users?q=alice` | Search match | 1 item |
| API-19 | P | GET `/api/users?q=zzz` | Search no match | 200, empty data |
| API-20 | P | GET `/api/users/1` | Existing user | 200, name "Alice Smith" |
| API-21 | N | GET `/api/users/999` | Non-existing user | 404 |
| API-22 | N | GET `/api/users/abc` | Non-integer id | 404 |
| API-23 | P | POST `/api/users` | Valid create with token | 201, id returned |
| API-24 | P | GET `/api/users/{new_id}` | Verify created user (chaining) | 200, same data |
| API-25 | N | POST `/api/users` | No token | 401 |
| API-26 | N | POST `/api/users` | Invalid token | 401 |
| API-27 | N | POST `/api/users` | Duplicate email | 409 |
| API-28 | N | POST `/api/users` | Duplicate email in different case | 409 |
| API-29 | N | POST `/api/users` | Missing name | 400 |
| API-30 | N | POST `/api/users` | Invalid email format | 400 |
| API-31 | B | POST `/api/users` | Name 1 char | 400 |
| API-32 | B | POST `/api/users` | Name 2 chars | 201 |
| API-33 | B | POST `/api/users` | Name 30 chars | 201 |
| API-34 | B | POST `/api/users` | Name 31 chars | 400 |
| API-35 | B | POST `/api/users` | Age 17 | 400 |
| API-36 | B | POST `/api/users` | Age 18 | 201 |
| API-37 | B | POST `/api/users` | Age 60 | 201 |
| API-38 | B | POST `/api/users` | Age 61 | 400 |
| API-39 | N | POST `/api/users` | Age as string "25" | 400 |
| API-40 | N | POST `/api/users` | Age as boolean `true` | 400 |
| API-41 | N | POST `/api/users` | Empty JSON object | 400, multiple errors |
| API-42 | P | PUT `/api/users/1` | Full update | 200, values changed |
| API-43 | N | PUT `/api/users/1` | Missing required field | 400 |
| API-44 | P | PATCH `/api/users/1` | Update age only | 200, other fields unchanged |
| API-45 | N | PATCH `/api/users/1` | Age 100 | 400 |
| API-46 | N | PUT `/api/users/999` | Update non-existing | 404 |
| API-47 | P | DELETE `/api/users/2` | Delete existing | 204, empty body |
| API-48 | N | DELETE `/api/users/2` | Delete again (idempotency) | 404 |
| API-49 | N | DELETE `/api/users/1` | No token | 401 |
| API-50 | P | GET `/api/delay/2`, `/api/status/418`, POST `/api/reset` | Response time about 2s; status code echo; reset restores 3 users | 200, 418, 200 |

> API-50 bundles three small checks, split them if you want. Call `POST /api/reset` before each test (use a pytest fixture) so tests stay independent.
