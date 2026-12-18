function problema_1_28()
  % Problema 1.28 (Alexander y Sadiku, 3.ª ed., sección 1.7): corriente y costo anual de una lámpara.
  % I = P/V; W = P t en 365 días; costo = W por la tarifa (0.12 dólares el kWh).
  W = 30 * 365 * 24 / 1000;   % kWh
  printf('a) I = %.6g A\n', 30 / 120);
  printf('W = %.6g kWh\n', W);
  printf('b) costo = %.6g dólares\n', W * 0.12);
end
