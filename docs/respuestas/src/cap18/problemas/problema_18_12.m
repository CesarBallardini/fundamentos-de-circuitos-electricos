function problema_18_12()
  % Problema 18.12 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): senoides amortiguadas.
  % a) e^(−3t) sen 10t u(t); b) e^(−4t) cos 10t u(t).
  % Planteo: Corrimiento en frecuencia: sen ω0t u(t) y cos ω0t u(t) amortiguadas por e^(−at) se transforman en
  % ω0/((a + jω)² + ω0²) y (a + jω)/((a + jω)² + ω0²).
  % Las respuestas son expresiones; el programa las escribe como texto.
  printf('a) F1(ω) = %s\n', '$\dfrac{10}{(3 + j\omega)^{2} + 100}$');
  printf('b) F2(ω) = %s\n', '$\dfrac{4 + j\omega}{(4 + j\omega)^{2} + 100}$');
end
