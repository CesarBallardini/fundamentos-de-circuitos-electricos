function ejemplo_11_17()
  % Ejemplo 11.17 (Alexander y Sadiku, 3.ª ed., sección 11.9, p. 487): factura con cargo por demanda.
  % Cargo por demanda 5 USD/kW; energía a 0.08 USD/kWh los primeros 50 000 kWh y 0.05 USD/kWh el resto.
  % Respuesta del libro: 19 500 USD.
  energia_kWh = 200e3; demanda_kW = 1600;
  cargo_demanda = 5 * demanda_kW;
  primer_escalon = min(energia_kWh, 50e3);
  cargo_energia = 0.08 * primer_escalon + 0.05 * (energia_kWh - primer_escalon);
  printf('cargo por demanda = %.6g USD\n', cargo_demanda);
  printf('cargo por energía = %.6g USD\n', cargo_energia);
  printf('costo = %.6g USD\n', cargo_demanda + cargo_energia);
end
