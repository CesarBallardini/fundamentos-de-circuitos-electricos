function problema_1_14()
  % Problema 1.14 (Alexander y Sadiku, 3.ª ed., secciones 1.4 y 1.5): carga hasta 1 s y potencia en 1 s.
  % q = ∫ i dt entre 0 y 1 s en forma cerrada; p = v i en t = 1 s.
  q = 10 * ((1 + 2*exp(-0.5)) - (0 + 2*exp(0)));   % C, 10[t + 2e^-0.5t] entre 0 y 1
  t = 1;                                           % s
  p = 5*cos(2*t) * 10*(1 - exp(-0.5*t));           % W
  printf('a) q = %.6g C\n', q);
  printf('b) p(1 s) = %.6g W\n', p);
end
