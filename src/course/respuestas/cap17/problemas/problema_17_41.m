function problema_17_41()
  % Problema 17.41 (Alexander y Sadiku, 3.ª ed., sección 17.4): ∣sen t∣ en un pasabajas de 2 H y 0.1 F ∥ 10 Ω.
  % H(s) = 5/(s^2 + s + 5); w0 = 2.
  T = pi;   % período [s]
  w0 = 2 * pi / T;   % frecuencia fundamental [rad/s]
  a0 = 2 / pi;   % valor medio (cd)
  an = @(n) -4 ./ (pi * (4 * n.^2 - 1));   % coeficientes de cos nω0t
  bn = @(n) 0 * n;   % coeficientes de sen nω0t
  c0 = a0;
  cn = @(n) (an(n) - 1j * bn(n)) / 2;   % coeficientes complejos
  h = @(s) 5 ./ (s.^2 + s + 5);   % vo/vent: 2 H en serie con 0.1 F ∥ 10 Ω
  salida = @(n) h(1j * n * w0) .* cn(n);   % coeficientes de la salida
  cd_salida = 0;
  if c0 ~= 0
    cd_salida = real(c0 * h(0));   % cd de la salida, H(0) c0
  end
  printf('vent(t) = %s V\n', '$\dfrac{2}{\pi} - \dfrac{4}{\pi}\displaystyle\sum_{n=1}^{\infty}\dfrac{\cos 2nt}{4n^2 - 1}$');
  printf('vo(t) = %s V\n', '$\dfrac{2}{\pi} - \dfrac{40}{\pi}\displaystyle\sum_{n=1}^{\infty}\dfrac{\cos(2nt - \theta_n)}{(4n^2 - 1)\sqrt{(10 - 8n^2)^2 + 16n^2}}$, $\theta_n = \tan^{-1}\dfrac{4n}{10 - 8n^2}$ (segundo cuadrante si $n \geq 2$)');
  printf('vo cd = %s V\n', texto(cd_salida));
  printf('Vo1, Vo2, Vo3 = %s V\n', texto(limpio(2 * salida(1:3))));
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
