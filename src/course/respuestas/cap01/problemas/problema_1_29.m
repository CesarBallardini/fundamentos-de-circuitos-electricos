function problema_1_29()
  % Problema 1.29 (Alexander y Sadiku, 3.ª ed., sección 1.7): costo de una comida.
  % W = Σ P t; costo = W por la tarifa (12 centavos el kWh).
  hornallas = 1.2 * (20 + 40 + 15 + 45) / 60;   % kWh
  horno = 1.8 * 30 / 60;                        % kWh
  W = hornallas + horno;
  printf('W = %.6g kWh\n', W);
  printf('costo = %.6g centavos\n', W * 12);
end
