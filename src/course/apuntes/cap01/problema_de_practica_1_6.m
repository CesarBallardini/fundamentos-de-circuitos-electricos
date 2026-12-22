function problema_de_practica_1_6()
  % Problema de práctica 1.6 (Alexander y Sadiku, 3.ª ed., sección 1.5, p. 13): el tiempo que tarda en consumir 30 kJ.
  % p = v i con 120 V y 15 A; t = w/p con w = 30 kJ.
  % Respuesta del libro: t = 16.667 s.
  v = 120; i = 15;   % V, A
  w = 30e3;          % J
  p = v * i;
  printf('p = %.6g W\n', p);
  printf('t = %.6g s\n', w / p);
end
