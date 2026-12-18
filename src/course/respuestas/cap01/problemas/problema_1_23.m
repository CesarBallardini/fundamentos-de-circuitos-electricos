function problema_1_23()
  % Problema 1.23 (Alexander y Sadiku, 3.ª ed., sección 1.7): costo mensual de un calentador.
  % W = P t; costo = W por la tarifa (0.10 dólares el kWh).
  P = 1.8;                 % kW
  horas = 15 / 60 * 30;    % h en el mes
  W = P * horas;           % kWh
  printf('W = %.6g kWh\n', W);
  printf('costo = %.6g dólares\n', W * 0.10);
end
