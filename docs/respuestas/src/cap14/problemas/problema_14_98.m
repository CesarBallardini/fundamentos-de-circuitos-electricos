function problema_14_98()
  % Problema 14.98 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): f0 de una curva resonante.
  % B = f2 − f1 y f0 = QB, con f1 = 432 Hz, f2 = 454 Hz y Q = 20.
  f1 = 432;
  f2 = 454;
  Q = 20;
  printf('f0 = %.6g Hz\n', Q * (f2 - f1));
end
