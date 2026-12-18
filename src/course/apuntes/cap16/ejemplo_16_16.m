function ejemplo_16_16()
  % Ejemplo 16.16 (Alexander y Sadiku, 3.ª ed., sección 16.6, p. 743): un filtro de segundo orden con un amplificador.
  % (R1 + R2)/(R1 R2 C1) = 100 y 1/(R1 R2 C1 C2) = 10^6, con R1 = R2 = 10 kohm.
  % Respuesta del libro: C1 = 2 uF y C2 = 5 nF.
  R1 = 10e3; R2 = 10e3;                % elegidos
  C1 = (R1 + R2) / (100 * R1 * R2);    % (R1 + R2)/(R1 R2 C1) = 100
  C2 = 1 / (1e6 * R1 * R2 * C1);       % 1/(R1 R2 C1 C2) = 10^6
  printf('C1 = %.6g µF\n', C1 * 1e6);
  printf('C2 = %.6g nF\n', C2 * 1e9);
end
