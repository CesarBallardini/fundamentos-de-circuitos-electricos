function ejemplo_15_13()
  % Ejemplo 15.13 (Alexander y Sadiku, 3.ª ed., sección 15.5, pp. 702–703): convolución con el escalón.
  % Convolución numérica en tres instantes, y la misma en el otro orden.
  % Respuesta del libro: y(t) = t²/2 para 0 < t < 1 y 1/2 para t > 1.
  rampa = @(t) t .* (t >= 0 & t < 1);   % g(t), figura 15.16
  escalon = @(t) 1 * (t >= 0);
  printf('y(t) = %s\n', 't²/2 entre 0 y 1 s; 1/2 después');
  printf('y en t = 0.5, 1, 2 s = %s\n', numeros(arrayfun(@(t) convolucion(rampa, escalon, t, 1, [], 0, 0), [0.5 1 2])));
  printf('y en t = 0.5, 1, 2 s por la convolución en el otro orden = %s\n', numeros(arrayfun(@(t) convolucion(escalon, rampa, t, [], 1, 0, 0), [0.5 1 2])));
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
