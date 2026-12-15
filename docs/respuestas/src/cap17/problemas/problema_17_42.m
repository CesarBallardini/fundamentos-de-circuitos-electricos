function problema_17_42()
  % Problema 17.42 (Alexander y Sadiku, 3.ª ed., sección 17.4): cuadrada de ±10 V en un integrador de 10 kΩ y 40 nF.
  % Integrador: H(s) = -1/(s R C), R C = 0.4 ms; w0 = pi.
  T = 2;   % período [s]
  w0 = 2 * pi / T;   % frecuencia fundamental [rad/s]
  a0 = 0;   % valor medio (cd)
  an = @(n) 0 * n;   % coeficientes de cos nω0t
  bn = @(n) 40 ./ (n * pi) .* mod(n, 2);   % coeficientes de sen nω0t
  c0 = a0;
  cn = @(n) (an(n) - 1j * bn(n)) / 2;   % coeficientes complejos
  h = @(s) -1 ./ (s * 10e3 * 40e-9);   % vo/vs del integrador: −1/(sRC)
  salida = @(n) h(1j * n * w0) .* cn(n);   % coeficientes de la salida
  cd_salida = 0;
  if c0 ~= 0
    cd_salida = real(c0 * h(0));   % cd de la salida, H(0) c0
  end
  printf('vo(t) = %s V\n', '$\dfrac{10^5}{\pi^2}\displaystyle\sum_{n\ \text{impar}}\dfrac{\cos n\pi t}{n^2}$');
  printf('Vo1, Vo3, Vo5 = %s V\n', texto(limpio(2 * salida([1 3 5]))));
  printf('vo pico = %s V\n', texto(40 / (pi^2 * 10e3 * 40e-9) * pi^2 / 8));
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
