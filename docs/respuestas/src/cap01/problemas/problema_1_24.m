function problema_1_24()
  % Problema 1.24 (Alexander y Sadiku, 3.ª ed., sección 1.7): costo de una lámpara encendida un día.
  % W = P t; costo = W por la tarifa (8.5 centavos el kWh).
  W = 40 * 24 / 1000;   % kWh
  printf('W = %.6g kWh\n', W);
  printf('costo = %.6g centavos\n', W * 8.5);
end
