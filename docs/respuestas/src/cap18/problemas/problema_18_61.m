function problema_18_61()
  % Problema 18.61 (Alexander y Sadiku, 3.ª ed., sección 18.7): transformada de (2 + cos ω0t)x(t).
  % y(t) = (2 + cos ω0t)·x(t).
  % Planteo: Linealidad y propiedad de modulación: cos ω0t·x(t) ⇔ ½[X(ω − ω0) + X(ω + ω0)].
  % La respuesta es una expresión; el programa la escribe como texto.
  printf('Y(ω) = %s\n', '$2X(\omega) + \tfrac{1}{2}\left[X(\omega - \omega_0) + X(\omega + \omega_0)\right]$');
end
