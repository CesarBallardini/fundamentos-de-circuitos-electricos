function problema_11_87()
  % Problema 11.87 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): R y fp de un circuito serie.
  % R = VR/I; fp = R/|Z|.
  R = 80 / 50e-3;   % Ω
  printf('R = %.6g Ω\n', R);
  printf('fp = %.6g\n', R / 3e3);
end
