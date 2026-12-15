function problema_17_36()
  % Problema 17.36 (Alexander y Sadiku, 3.ª ed., sección 17.4): diente de sierra en un lazo de 5 Ω, 1 H y 100 mF.
  % Y(s) = s/(s^2 + 5s + 10); w0 = 2 pi.
  T = 1;   % período [s]
  w0 = 2 * pi / T;   % frecuencia fundamental [rad/s]
  a0 = 5;   % valor medio (cd)
  an = @(n) 0 * n;   % coeficientes de cos nω0t
  bn = @(n) 10 ./ (n * pi);   % coeficientes de sen nω0t
  c0 = a0;
  cn = @(n) (an(n) - 1j * bn(n)) / 2;   % coeficientes complejos
  h = @(s) s ./ (s.^2 + 5 * s + 10);   % io/vs: admitancia del lazo serie 5 Ω, 1 H, 100 mF
  salida = @(n) h(1j * n * w0) .* cn(n);   % coeficientes de la salida
  cd_salida = 0;
  if c0 ~= 0
    cd_salida = real(c0 * h(0));   % cd de la salida, H(0) c0
  end
  printf('vs(t) = %s V\n', '$5 + \dfrac{10}{\pi}\displaystyle\sum_{n=1}^{\infty}\dfrac{\text{sen}\,2n\pi t}{n}$');
  printf('io(t) = %s A\n', '$\displaystyle\sum_{n=1}^{\infty}\dfrac{20\cos(2n\pi t - \theta_n)}{\sqrt{(10 - 4n^2\pi^2)^2 + 100n^2\pi^2}}$, $\theta_n = \tan^{-1}\dfrac{10n\pi}{10 - 4n^2\pi^2}$ (segundo cuadrante)');
  printf('Io1, Io2, Io3 = %s A\n', texto(limpio(2 * salida(1:3))));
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
