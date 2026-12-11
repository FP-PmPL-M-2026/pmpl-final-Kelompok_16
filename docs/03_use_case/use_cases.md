# Use Cases: Langit Kita CLI
![Use case diagram](use_case_diagram.png)

## <span style="background-color: rgba(243, 231, 155, 0.35); color: #000000; padding: 2px 6px; border-radius: 4px;">UC1 : Check Weather by Location Name</span>
- **Actor:** User
- **Requirement:** R1
- **Main steps:**
  1. User types: `<location name>`
  2. App shows the menu options
  3. User selects: `<menu option>` from the main menu
  4. App shows the current weather in the location user inputs
  5. App reshows the menu options: `<4 other UCs>`, `<another location>` or `<quit program>`
  6. App loops the steps if user select `<another location>`

## <span style="background-color: rgba(250, 178, 127, 0.35); color: #000000; padding: 2px 6px; border-radius: 4px;">UC2 : Check 7-Day weather Forecast</span>
- **Actor:** User
- **Requirement:** R2
- **Main steps:**
  1. User types: `<location name>`
  2. App shows the menu options
  3. User selects: `<menu option>` from the main menu
  4. App shows the weather forecast for the next 7 days in the location user inputs
  5. App reshows the menu options: `<4 other UCs>`, `<another location>` or `<quit program>`
  6. App loops the steps if user select `<another location>`

## <span style="background-color: rgba(235, 127, 134, 0.25); color: #000000; padding: 2px 6px; border-radius: 4px;">UC3 : Check temperature</span>
- **Actor:** User
- **Requirement:** R3
- **Main steps:**
  1. User types: `<location name>`
  2. App shows the menu options
  3. User selects: `<menu option>` from the main menu
  4. App shows the current temperature in the location user inputs
  5. App reshows the menu options: `<4 other UCs>`, `<another location>` or `<quit program>`
  6. App loops the steps if user select `<another location>`

## <span style="background-color: rgba(185, 94, 154, 0.25); color: #000000; padding: 2px 6px; border-radius: 4px;">UC4 : Select Temperature Unit</span>
- **Actor:** User
- **Requirement:** R4
- **Main steps:**
  1. User selects `<temperature unit>` (Celcius, Reamur, Fahrenheit, or Kelvin; defaults to Celcius if omitted)
  2. App shows the current temperature in the selected (or default) unit

## <span style="background-color: rgba(92, 83, 165, 0.25); color: #000000; padding: 2px 6px; border-radius: 4px;">UC5 : Check Air Quality</span>
- **Actor:** User
- **Requirement:** R5
- **Main steps:**
  1. User types: `<location name>`
  2. App shows the menu options
  3. User selects: `<menu option>` from the main menu
  4. App shows the current air quality in the location user inputs
  5. App reshows the menu options: `<4 other UCs>`, `<another location>` or `<quit program>`
  6. App loops the steps if user select `<another location>`