function problema_17_11()
  % Problema 17.11 (Alexander y Sadiku, 3.ª ed., sección 17.2): rampa de 0 a 1, meseta de 1 y cero, T = 4 s.
  % cn = (1/4)[j e^(-ja)/a + (1 - e^(ja))/a^2], con a = n pi/2.
  T = 4;   % período [s]
  c0 = 3 / 8;   % valor medio (cd)
  cn = @(n) (1j * exp(-1j * n * pi / 2) ./ (n * pi / 2) + (1 - exp(1j * n * pi / 2)) ./ (n * pi / 2).^2) / 4;   % coeficientes complejos (n >= 1)
  printf('cn = %s\n', '$\dfrac14\left[\dfrac{j e^{-jn\pi/2}}{n\pi/2} + \dfrac{1 - e^{jn\pi/2}}{(n\pi/2)^2}\right]$, $n \neq 0$; $c_0 = \dfrac38$');
  printf('c0 = %s\n', texto(limpio(c0)));
  printf('c1…c3 = %s\n', texto(limpio(cn(1:3))));
  printf('y(t) = %s\n', '$\displaystyle\sum_{n=-\infty}^{\infty} c_n e^{jn\pi t/2}$');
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
