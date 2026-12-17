function problema_15_41()
  % Problema 15.41 (Alexander y Sadiku, 3.ª ed., sección 15.5): convolución de un pulso con una señal de tres tramos.
  % Convolución numérica en t = 2, 4, ..., 14 s; la respuesta en texto resulta de Z = X Y.
  senal_x = @(t) 2 * (t >= 0 & t < 6);                                     % figura 15.36
  senal_y = @(t) 4 * (t >= 0 & t < 2) - 4 * (t >= 2 & t < 6) + 4 * (t >= 6 & t < 8);
  printf('z(t) = %s\n', '$8t\,u(t) - 16(t - 2)\,u(t - 2) + 8(t - 6)\,u(t - 6) + 8(t - 8)\,u(t - 8) - 16(t - 12)\,u(t - 12) + 8(t - 14)\,u(t - 14)$');
  printf('z(t) en t = 2, 4, 6, 8, 10, 12, 14 s = %s\n', numeros(arrayfun(@(t) convolucion(senal_x, senal_y, t, 6, [2 6 8], 0, 0), 2:2:14)));
  printf('z(t) en t = 2, 4, 6, 8, 10, 12, 14 s por la convolución en el otro orden = %s\n', numeros(arrayfun(@(t) convolucion(senal_y, senal_x, t, [2 6 8], 6, 0, 0), 2:2:14)));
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
