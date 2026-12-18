function problema_9_72()
  % Problema 9.72 (Alexander y Sadiku, 3.ª ed., sección 9.7): impedancia entre dos terminales.
  % Análisis nodal con 1 A inyectado entre a y b.
  % Nodos: a = 1, t = 2, u = 3, p = 4, q = 5; b = 0 (referencia).
  ramas = [1 2 6j; 2 3 -9j; 1 4 6j; 2 4 6j; 2 5 -9j; 3 5 -9j; 4 5 20; 4 0 20; 5 0 10];
  imprimir_fasor('Zab', entrada(ramas, 5, 1), ' Ω');
end

function imprimir_fasor(nombre, z, unidad)
  % Imprime «nombre = a+bj unidad» y debajo la forma polar «nombre = módulo∠ángulo° unidad».
  % Una parte menor que 1e-9 del módulo es un residuo de redondeo: vale 0.
  a = real(z);
  b = imag(z);
  if abs(a) < 1e-9 * abs(z), a = 0; end
  if abs(b) < 1e-9 * abs(z), b = 0; end
  printf('%s = %.6g%+.6gj%s\n', nombre, a, b, unidad);
  printf('%s = %.6g∠%.6g°%s\n', nombre, abs(complex(a, b)), angle(complex(a, b)) * 180 / pi, unidad);
end

function Z = entrada(ramas, n, a)
  % Impedancia entre el nodo a y la referencia (0): tensión de a con 1 A inyectado en a (Y v = i).
  % ramas: una fila por impedancia, [nodo nodo Z]; n: cantidad de nodos sin contar la referencia.
  Y = zeros(n);
  for k = 1:size(ramas, 1)
    p = real(ramas(k, 1)); q = real(ramas(k, 2)); y = 1 / ramas(k, 3);
    if p > 0, Y(p, p) = Y(p, p) + y; end
    if q > 0, Y(q, q) = Y(q, q) + y; end
    if p > 0 && q > 0, Y(p, q) = Y(p, q) - y; Y(q, p) = Y(q, p) - y; end
  end
  i = zeros(n, 1);
  i(a) = 1;
  v = Y \ i;
  Z = v(a);
end
