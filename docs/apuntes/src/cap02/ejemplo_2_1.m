function ejemplo_2_1()
  % Ejemplo 2.1 (Alexander y Sadiku, 3.ª ed., sección 2.2, p. 34): la resistencia de una plancha.
  % Una plancha toma 2 A de una línea de 120 V: por la ley de Ohm, R = v/i.
  % Respuesta del libro: R = 60 Ω.
  v = 120;  % tensión de la línea, V
  i = 2;    % corriente de la plancha, A
  R = v / i;
  printf('R = %.6g Ω\n', R);
end
