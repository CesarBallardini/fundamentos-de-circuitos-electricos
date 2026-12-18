function problema_18_41()
  % Problema 18.41 (Alexander y Sadiku, 3.ª ed., sección 18.4): tensión de nodo con un impulso de corriente.
  % Fuente e^(−2t)u(t) V con 2 Ω en serie hacia un nodo con 1 F, 0.5 H y una fuente 2δ(t) A a tierra.
  % Planteo: Nodo: (V − Vs)/2 + jωV + V/(j0.5ω) = 2, con Vs = 1/(2 + jω) y la fuente de impulso, 2.
  % La respuesta es una expresión; el programa la escribe como texto.
  printf('V(ω) = %s\n', '$\dfrac{j\omega(9 + j4\omega)}{(2 + j\omega)(4 - 2\omega^{2} + j\omega)}$');
end
