function ejemplo_B_5()
  % Ejemplo B.5 (Alexander y Sadiku, 3.ª ed., sección B.3, p. A-15): raíz cuadrada y cuarta potencia de A = 6 + j8.
  % A = 10∠53.13°: la raíz toma la mitad del ángulo y la potencia, cuatro veces el ángulo.
  % Octave imprime con printf sólo la parte real de un complejo: se imprimen abs() y angle() por separado.
  % Respuesta del libro: a) 3.162∠26.56° (exacto, 26.5651°), b) 10 000∠212.52°.
  A = 6 + 8i;
  raiz = sqrt(A);   % la raíz principal
  potencia = A^4;
  printf('a) módulo de la raíz = %.6g\n', abs(raiz));
  printf('a) ángulo de la raíz = %.6g °\n', angle(raiz) * 180 / pi);
  printf('b) módulo de A^4 = %.6g\n', abs(potencia));
  printf('b) ángulo de A^4 = %.6g °\n', mod(angle(potencia) * 180 / pi, 360));
end
