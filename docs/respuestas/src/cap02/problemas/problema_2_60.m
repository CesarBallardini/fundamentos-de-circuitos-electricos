function problema_2_60()
  % Problema 2.60 (Alexander y Sadiku, 3.ª ed., sección 2.8): las tres lámparas en paralelo.
  % R = p/I^2 con la corriente del 2.59; en paralelo cada una recibe 100 V: I = 100/R.
  i_serie = (30 + 40 + 50) / 100;   % corriente del problema 2.59
  R = [30 40 50] / i_serie^2;
  printf('I 30 W = %.6g A\n', 100 / R(1));
  printf('I 40 W = %.6g A\n', 100 / R(2));
  printf('I 50 W = %.6g A\n', 100 / R(3));
end
