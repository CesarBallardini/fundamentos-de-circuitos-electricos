function problema_1_30()
  % Problema 1.30 (Alexander y Sadiku, 3.ª ed., sección 1.7): factura mensual con tarifa escalonada.
  % Cargo fijo más cada escalón por su tarifa.
  consumo = 1218;   % kWh
  costo = 6 + 0.02 * min(consumo, 250) + 0.07 * max(consumo - 250, 0);   % dólares
  printf('costo = %.6g dólares\n', costo);
end
