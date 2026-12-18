function ejemplo_B_1()
  % Ejemplo B.1 (Alexander y Sadiku, 3.ª ed., sección B.1, pp. A-10 y A-11): un número en cada cuadrante.
  % z1 = 6 + j8, z2 = 6 - j8, z3 = -6 + j8, z4 = -6 - j8 (figura B.2). angle() corrige el cuadrante, como
  % atan2; el ángulo se da entre 0° y 360°, como el libro.
  % Respuesta del libro: 10∠53.13°, 10∠306.87°, 10∠126.87° y 10∠233.13°.
  z = [6 + 8i, 6 - 8i, -6 + 8i, -6 - 8i];
  incisos = 'abcd';
  for k = 1:4
    printf('%s) r%d = %.6g\n', incisos(k), k, abs(z(k)));
    printf('%s) θ%d = %.6g °\n', incisos(k), k, mod(angle(z(k)) * 180 / pi, 360));
  end
end
