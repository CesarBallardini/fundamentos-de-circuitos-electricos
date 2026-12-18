function problema_4_25()
  % Problema 4.25 (Alexander y Sadiku, 3.ª ed., sección 4.4): un único lazo después de tres transformaciones.
  % Tres fuentes de corriente con su resistor pasan a fuentes de tensión; lazo de 20 ohm; vo = -2 i.
  i = (18 + 30 + 30 - 12) / (9 + 5 + 2 + 4);
  printf('vo = %.6g V\n', -2 * i);
end
