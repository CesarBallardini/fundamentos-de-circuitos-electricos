function problema_1_27()
  % Problema 1.27 (Alexander y Sadiku, 3.ª ed., sección 1.7): carga, energía y costo de cargar una batería.
  % q = I t; W = ∫ v I dt con v lineal en t; costo = W por la tarifa (9 centavos el kWh).
  I = 3;                                   % A
  horas = 4;                               % h
  q = I * horas * 3600;                    % C
  W_wh = I * (10*horas + horas^2 / 4);     % Wh, integral de (10 + t/2) 3 entre 0 y 4 h
  printf('a) q = %.6g C\n', q);
  printf('b) W = %.6g kJ\n', W_wh * 3600 / 1e3);
  printf('c) costo = %.6g centavos\n', W_wh / 1e3 * 9);
end
