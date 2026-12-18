function problema_1_31()
  % Problema 1.31 (Alexander y Sadiku, 3.ª ed., sección 1.7): costo anual de una computadora y una lámpara.
  % W = Σ P t por día, por 365 días; costo = W por la tarifa (0.12 dólares el kWh).
  por_dia = (120 * 4 + 60 * 8) / 1000;   % kWh
  W = por_dia * 365;
  printf('W = %.6g kWh\n', W);
  printf('costo = %.6g dólares\n', W * 0.12);
end
