function problema_1_39()
  % Problema 1.39 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): costo de un televisor.
  % W = P t; costo = W por la tarifa (10 centavos el kWh).
  W = 600 * 4 / 1000;   % kWh
  printf('W = %.6g kWh\n', W);
  printf('costo = %.6g centavos\n', W * 10);
end
