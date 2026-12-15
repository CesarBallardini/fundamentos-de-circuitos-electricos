function problema_18_28()
  % Problema 18.28 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): inversas de transformadas con impulsos.
  % Inversas de transformadas con impulsos: πδ(ω), 10δ(ω + 2), 20δ(ω − 1) y 5πδ(ω), por factores racionales.
  % Planteo: G(ω)δ(ω − ω0) = G(ω0)δ(ω − ω0) y δ(ω − ω0) ⇔ e^(jω0t)/2π; d) 5πδ(ω)/(5 + jω) = πδ(ω) y 5/(jω(5 + jω)) =
  % 1/jω − 1/(5 + jω), así que suma U(ω) − 1/(5 + jω).
  % Las respuestas son expresiones; el programa las escribe como texto.
  printf('a) f(t) = %s\n', '$\dfrac{1}{20}$');
  printf('b) f(t) = %s\n', '$\dfrac{(-2 + j)e^{-j2t}}{2\pi}$');
  printf('c) f(t) = %s\n', '$\dfrac{(1 - j)e^{jt}}{\pi}$');
  printf('d) f(t) = %s\n', '$(1 - e^{-5t})u(t)$');
end
