function ejemplo_15_12()
  % Ejemplo 15.12 (Alexander y Sadiku, 3.ª ed., sección 15.5, pp. 699–701): convolución de dos pulsos.
  % Convolución numérica en siete instantes, y la misma en el otro orden.
  % Respuesta del libro: y(t) = 0 para t < 1, 2t − 2 entre 1 y 2, 2 entre 2 y 3, 8 − 2t entre 3 y 4, 0 para t > 4.
  pulso_1 = @(t) 2 * (t >= 0 & t < 1);   % figura 15.10
  pulso_2 = @(t) 1 * (t >= 1 & t < 3);
  printf('y(t) = %s\n', 'trapecio: 0 hasta 1 s, sube a 2 en 2 s, 2 hasta 3 s, baja a 0 en 4 s');
  printf('y en t = 1, 1.5, 2, 2.5, 3, 3.5, 4 s = %s\n', numeros(arrayfun(@(t) convolucion(pulso_1, pulso_2, t, 1, [1 3], 0, 1), [1 1.5 2 2.5 3 3.5 4])));
  printf('y en t = 1, 1.5, 2, 2.5, 3, 3.5, 4 s por la convolución en el otro orden = %s\n', numeros(arrayfun(@(t) convolucion(pulso_2, pulso_1, t, [1 3], 1, 1, 0), [1 1.5 2 2.5 3 3.5 4])));
end

function y = convolucion(x, h, t, cortes_x, cortes_h, inicio_x, inicio_h)
  % (x * h)(t) = integral de x(l) h(t - l) dl, con l desde el comienzo de x hasta t menos el comienzo de h,
  % por tramos entre los saltos de x (cortes_x) y los de h(t - l) (t menos cada uno de cortes_h).
  a = inicio_x;
  b = t - inicio_h;
  y = 0;
  if b <= a, return; end
  c = [cortes_x, t - cortes_h];
  puntos = unique([a, c(c > a & c < b), b]);
  for k = 1:numel(puntos) - 1
    y = y + integral(@(l) x(l) .* h(t - l), puntos(k), puntos(k + 1), 'AbsTol', 1e-12, 'RelTol', 1e-10);
  end
end

function texto = numeros(valores)
  % Texto de uno o varios números: 6 cifras, complejos como a+bj y las partes de redondeo en cero.
  cero = 1e-9 * max(abs(valores(:)));   % menor que esto, relativo al mayor, es redondeo
  partes = cell(1, numel(valores));
  for k = 1:numel(valores)
    re = real(valores(k));
    im = imag(valores(k));
    if abs(re) <= cero, re = 0; end
    if abs(im) <= cero, im = 0; end
    partes{k} = sprintf('%.6g', re + 0);
    if im ~= 0, partes{k} = [partes{k} sprintf('%+.6gj', im)]; end
  end
  texto = strjoin(partes, ', ');
end
