function ejemplo_2_16()
  % Ejemplo 2.16 (Alexander y Sadiku, 3.ª ed., sección 2.8, pp. 59–60): tres lámparas y una batería de 9 V.
  % 20 W en paralelo con la batería; 15 W y 10 W en serie en la otra rama (figura 2.56).
  % Respuesta del libro (corregida): I = 5 A, I1 = 2.222 A, I2 = 2.778 A, R1 = 4.05 Ω, R2 = 1.944 Ω, R3 = 1.296 Ω.
  V = 9;
  p1 = 20; p2 = 15; p3 = 10;
  I = (p1 + p2 + p3) / V;   % la batería entrega toda la potencia
  I1 = p1 / V;              % la lámpara de 20 W tiene los 9 V
  I2 = I - I1;              % LCK
  printf('I = %.6g A\n', I);
  printf('I1 = %.6g A\n', I1);
  printf('I2 = %.6g A\n', I2);
  printf('R1 = %.6g Ω\n', p1 / I1^2);
  printf('R2 = %.6g Ω\n', p2 / I2^2);
  printf('R3 = %.6g Ω\n', p3 / I2^2);
end
