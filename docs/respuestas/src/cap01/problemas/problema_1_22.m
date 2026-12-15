function problema_1_22()
  % Problema 1.22 (Alexander y Sadiku, 3.ª ed., sección 1.7): carga que deposita un rayo en un avión.
  % q = I t con corriente constante.
  I = 30e3;   % A
  t = 2e-3;   % s
  printf('q = %.6g C\n', I * t);
end
