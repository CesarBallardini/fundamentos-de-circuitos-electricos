function ejemplo_17_8()
  % Ejemplo 17.8 (Alexander y Sadiku, 3.ª ed., sección 17.5, p. 780): potencia promedio con tres componentes.
  % V = I 10/(1 + j 20 w) en cada frecuencia; P = Vcd Icd + sum Re(Vn conj(In))/2.
  % Respuesta del libro: Vdc = 20 V, V1 = 4.994/-77.14, V3 = 0.9999/-54.05; P = 41.30 W (imprime 41.5: errata).
  amplitud = [2 10 6];   % A
  w = [0 1 3];           % rad/s
  fase = [0 10 35];      % grados
  I = amplitud .* exp(1j * fase * pi / 180);
  v = I * 10 ./ (1 + 20j * w);
  p = real(v(1)) * real(I(1)) + sum(0.5 * real(v(2:3) .* conj(I(2:3))));
  printf('Vdc = %s V\n', texto(real(v(1))));
  printf('V1 amplitud = %s V\n', texto(abs(v(2))));
  printf('V1 fase = %s °\n', texto(angle(v(2)) * 180 / pi));
  printf('V3 amplitud = %s V\n', texto(abs(v(3))));
  printf('V3 fase = %s °\n', texto(angle(v(3)) * 180 / pi));
  printf('P = %s W\n', texto(p));
end

function x = limpio(x)
  % Pone en cero los restos de redondeo (menos de 1e-12 de la escala) y quita el signo de los ceros.
  escala = max([1, abs(x(:)).']);
  re = real(x);
  im = imag(x);
  re(abs(re) < 1e-12 * escala) = 0;
  im(abs(im) < 1e-12 * escala) = 0;
  if all(im == 0)
    x = re + 0;
  else
    x = complex(re + 0, im + 0);
  end
end

function s = texto(x)
  % Números con 6 cifras separados por comas; un complejo se escribe a+bj.
  partes = cell(1, numel(x));
  for k = 1:numel(x)
    if imag(x(k)) == 0
      partes{k} = sprintf('%.6g', real(x(k)));
    else
      partes{k} = sprintf('%.6g%+.6gj', real(x(k)), imag(x(k)));
    end
  end
  s = strjoin(partes, ', ');
end
