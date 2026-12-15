function problema_1_10()
  % Problema 1.10 (Alexander y Sadiku, 3.ª ed., secciones 1.4 y 1.5): carga que deposita un rayo.
  % q = I t con corriente constante.
  I = 8e3;     % A
  t = 15e-6;   % s
  printf('q = %.6g C\n', I * t);
end
