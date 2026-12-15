function ejemplo_A_1()
  % Ejemplo A.1 (Alexander y Sadiku, 3.ª ed., apéndice A, sección A.1, pp. A-2–A-3): regla de Cramer de 2 × 2.
  % Sistema 4x1 - 3x2 = 17, -3x1 + 5x2 = -21; xk = Δk/Δ, con Δk el determinante de A con la columna k cambiada por b.
  % Respuesta del libro: Δ = 11, Δ1 = 22, Δ2 = -33; x1 = 2, x2 = -3.
  A = [ 4 -3;
       -3  5];
  b = [17; -21];
  delta = det(A);
  printf('Δ = %.6g\n', delta);
  n = numel(b);
  x = zeros(n, 1);
  for k = 1:n
    Ak = A;
    Ak(:, k) = b;   % columna k reemplazada por b
    x(k) = det(Ak) / delta;
    printf('Δ%d = %.6g\n', k, det(Ak));
  end
  for k = 1:n
    printf('x%d = %.6g\n', k, x(k));
  end
end
