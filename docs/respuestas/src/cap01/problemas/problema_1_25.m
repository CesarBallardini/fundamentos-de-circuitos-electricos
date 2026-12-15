function problema_1_25()
  % Problema 1.25 (Alexander y Sadiku, 3.ª ed., sección 1.7): costo mensual de un tostador.
  % W = P t; costo = W por la tarifa (9 centavos el kWh).
  W = 1.2 * (4 / 60) * 30;   % kWh
  printf('W = %.6g kWh\n', W);
  printf('costo = %.6g centavos\n', W * 9);
end
