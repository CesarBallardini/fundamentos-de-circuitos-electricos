function problema_6_29()
  % Problema 6.29 (Alexander y Sadiku, 3.ª ed., sección 6.3): dos redes de capacitores iguales.
  % Figura 6.61 con C = 1: a) C + (C serie 1.5C); b) 2C serie 2C.
  serie = @(c) 1 / sum(1 ./ c);   % capacitores en serie: serie([C1 C2 ...])
  c = 1;
  xb = c + serie([c c]);
  Ca = c + serie([c xb]);
  Cb = serie([c + c, c + c]);
  printf('a) Ceq/C = %.6g\n', Ca);
  printf('b) Ceq/C = %.6g\n', Cb);
end
