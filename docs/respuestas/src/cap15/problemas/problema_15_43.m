function problema_15_43()
  % Problema 15.43 (Alexander y Sadiku, 3.ª ed., sección 15.5): tres convoluciones de la figura.
  % Convolución numérica en t = 0.5, 1.5 y 2.5 s; las respuestas en texto resultan del producto de transformadas.
  pulso_a = @(t) 1 * (t >= 0 & t < 1);          % a) pulso entre 0 y 1 s
  rampa = @(t) min(max(t, 0), 1);                % a) t u(t) - (t - 1) u(t - 1)
  escalon = @(t) 1 * (t >= 0);                   % b) u(t)
  exponencial = @(t) 2 * exp(-t) .* (t >= 0);    % b) 2 e^(-t) u(t)
  pulso_c = @(t) 1 * (t >= -1 & t < 1);          % c) pulso entre -1 y 1 s
  triangulo = @(t) max(1 - abs(t - 1), 0);       % c) triángulo entre 0 y 2 s
  printf('a) y(t) = %s\n', '$0.5t^{2}\,u(t) - (t - 1)^{2}\,u(t - 1) + 0.5(t - 2)^{2}\,u(t - 2)$');
  printf('a) y en t = 0.5, 1.5, 2.5 s = %s\n', numeros(arrayfun(@(t) convolucion(pulso_a, rampa, t, 1, 1, 0, 0), [0.5 1.5 2.5])));
  printf('b) y(t) = %s\n', '$2 - 2e^{-t}$');
  printf('b) y en t = 0.5, 1.5, 2.5 s = %s\n', numeros(arrayfun(@(t) convolucion(escalon, exponencial, t, [], [], 0, 0), [0.5 1.5 2.5])));
  printf('c) y(t) = %s\n', '$0.5(t + 1)^{2}\,u(t + 1) - t^{2}\,u(t) + (t - 2)^{2}\,u(t - 2) - 0.5(t - 3)^{2}\,u(t - 3)$');
  printf('c) y en t = 0.5, 1.5, 2.5 s = %s\n', numeros(arrayfun(@(t) convolucion(pulso_c, triangulo, t, 1, 1, -1, 0), [0.5 1.5 2.5])));
  printf('a) y en t = 0.5, 1.5, 2.5 s por la convolución en el otro orden = %s\n', numeros(arrayfun(@(t) convolucion(rampa, pulso_a, t, 1, 1, 0, 0), [0.5 1.5 2.5])));
  printf('b) y en t = 0.5, 1.5, 2.5 s por la convolución en el otro orden = %s\n', numeros(arrayfun(@(t) convolucion(exponencial, escalon, t, [], [], 0, 0), [0.5 1.5 2.5])));
  printf('c) y en t = 0.5, 1.5, 2.5 s por la convolución en el otro orden = %s\n', numeros(arrayfun(@(t) convolucion(triangulo, pulso_c, t, 1, 1, 0, -1), [0.5 1.5 2.5])));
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
