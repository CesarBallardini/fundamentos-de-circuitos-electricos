function problema_de_practica_4_5()
  % Problema de práctica 4.5 (Alexander y Sadiku, 3.ª ed., sección 4.3, p. 135): superposición con tres fuentes.
  % LTK del lazo de la figura 4.14 con i2 = I − Is en el resistor de 2 Ω: 16·I = E1 − E2 + 2·Is.
  % Respuesta del libro: I = 0.75 A.
  corriente = @(e1, e2, is) (e1 - e2 + 2 * is) / (6 + 2 + 8);
  printf('I por 16 V = %.6g A\n', corriente(16, 0, 0));
  printf('I por 12 V = %.6g A\n', corriente(0, 12, 0));
  printf('I por 4 A = %.6g A\n', corriente(0, 0, 4));
  printf('I = %.6g A\n', corriente(16, 12, 4));
end
