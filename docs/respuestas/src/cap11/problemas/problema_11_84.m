function problema_11_84()
  % Problema 11.84 (Alexander y Sadiku, 3.ª ed., sección 11.9): costo anual con cargo por demanda.
  % Costo = 30 USD/kVA · demanda + 0.04 USD/kWh · energía; tarifa única = costo/energía.
  energia_kWh = 1200e3; demanda_kVA = 2400;
  costo = 30 * demanda_kVA + 0.04 * energia_kWh;
  printf('a) costo anual = %.6g USD\n', costo);
  printf('b) tarifa única = %.6g USD/kWh\n', costo / energia_kWh);
end
