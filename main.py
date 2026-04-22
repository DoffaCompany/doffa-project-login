İŞ: C# ile basit bir kullanıcı giriş (login) sistemi oluşturma. `Login.cs` ana sınıf olacak ve kullanıcı kimlik doğrulama mantığını içerecek. Ayrıca bir `User.cs` modeli ve bir `README.md` dosyası da hazırlanacak.

```csharp
// User.cs
using System;

namespace LoginSystem
{
    public class User
    {
        public string Username { get; private set; }
        public string PasswordHash { get; private set; } // Şifre hash'i tutulmalı, düz metin değil!

        public User(string username, string passwordHash)
        {
            if (string.IsNullOrWhiteSpace(username))
            {
                throw new ArgumentException("Kullanıcı adı boş olamaz.", nameof(username));
            }
            if (string.IsNullOrWhiteSpace(passwordHash))
            {
                throw new ArgumentException("Şifre hash'i boş olamaz.", nameof(passwordHash));
            }

            Username = username;
            PasswordHash = passwordHash;
        }

        // Gerçek uygulamada şifre hash'leme için güvenli bir yöntem kullanılmalı (örn: BCrypt, Argon2)
        // Bu sadece bir demo örneğidir.
        public static string HashPassword(string password)
        {
            // Basit bir demo için SHA256 veya benzeri bir algoritma kullanılabilir
            // Ancak gerçek uygulamada daha güçlü, tuzlama (salting) içeren algoritmalar tercih edilmelidir.
            using (var sha256 = System.Security.Cryptography.SHA256.Create())
            {
                var bytes = System.Text.Encoding.UTF8.GetBytes(password);
                var hash = sha256.ComputeHash(bytes);
                return BitConverter.ToString(hash).Replace("-", "").ToLowerInvariant();
            }
        }

        public bool VerifyPassword(string password)
        {
            return PasswordHash == HashPassword(password);
        }
    }
}

```

```csharp
// Login.cs (LoginService.cs olarak da adlandırılabilir)
using System;
using System.Collections.Generic;
using System.Linq;

namespace LoginSystem
{
    public class LoginService
    {
        // Basit bir örnek için kullanıcıları bellekte tutan bir "veritabanı"
        private readonly Dictionary<string, User> _users;

        public LoginService()
        {
            _users = new Dictionary<string, User>(StringComparer.OrdinalIgnoreCase);
            // Örnek kullanıcılar ekleyelim
            AddUser("admin", "password123");
            AddUser("user1", "securepass");
        }

        /// <summary>
        /// Sisteme yeni bir kullanıcı ekler.
        /// Gerçek uygulamada bu method dışarıdan erişilebilir olmamalı veya yetkilendirme gerektirmelidir.
        /// </summary>
        /// <param name="username">Kullanıcı adı.</param>
        /// <param name="rawPassword">Düz metin şifre.</param>
        public bool AddUser(string username, string rawPassword)
        {
            if (_users.ContainsKey(username))
            {
                Console.WriteLine($"Hata: '{username}' kullanıcı adı zaten mevcut.");
                return false;
            }

            try
            {
                string hashedPassword = User.HashPassword(rawPassword);
                var newUser = new User(username, hashedPassword);
                _users.Add(username, newUser);
                Console.WriteLine($"'{username}' kullanıcısı başarıyla eklendi.");
                return true;
            }
            catch (ArgumentException ex)
            {
                Console.WriteLine($"Kullanıcı ekleme hatası: {ex.Message}");
                return false;
            }
        }

        /// <summary>
        /// Kullanıcı adı ve şifre ile giriş yapmayı dener.
        /// </summary>
        /// <param name="username">Giriş yapılacak kullanıcı adı.</param>
        /// <param name="password">Kullanıcının girdiği şifre (düz metin).</param>
        /// <returns>Giriş başarılıysa true, değilse false.</returns>
        public bool Login(string username, string password)
        {
            if (string.IsNullOrWhiteSpace(username) || string.IsNullOrWhiteSpace(password))
            {
                Console.WriteLine("Kullanıcı adı veya şifre boş bırakılamaz.");
                return false;
            }

            if (_users.TryGetValue(username, out User user))
            {
                if (user.VerifyPassword(password))
                {
                    Console.WriteLine($"'{username}' başarıyla giriş yaptı!");
                    return true;
                }
                else
                {
                    Console.WriteLine("Hatalı şifre.");
                    return false;
                }
            }
            else
            {
                Console.WriteLine($"'{username}' kullanıcı adı bulunamadı.");
                return false;
            }
        }

        /// <summary>
        /// Tüm kayıtlı kullanıcıları (yalnızca kullanıcı adlarını) listeler.
        /// </summary>
        public void ListUsers()
        {
            if (_users.Any())
            {
                Console.WriteLine("Kayıtlı Kullanıcılar:");
                foreach (var userEntry in _users)
                {
                    Console.WriteLine($"- {userEntry.Key}");
                }
            }
            else
            {
                Console.WriteLine("Henüz kayıtlı kullanıcı bulunmuyor.");
            }
        }
    }
}

```

```csharp
// Program.cs (Uygulamayı test etmek için örnek bir başlangıç noktası)
using System;

namespace LoginSystem
{
    class Program
    {
        static void Main(string[] args)
        {
            Console.WriteLine("Doffa AI - Basit C# Login Sistemi");

            var loginService = new LoginService();

            // Kayıtlı kullanıcıları listele
            loginService.ListUsers();
            Console.WriteLine("--------------------");

            // Başarılı giriş denemeleri
            loginService.Login("admin", "password123");
            loginService.Login("user1", "securepass");
            Console.WriteLine("--------------------");

            // Hatalı giriş denemeleri
            loginService.Login("admin", "yanlissifre");
            loginService.Login("nonexistent", "herhangisifre");
            loginService.Login("user1", "yanlissifre");
            Console.WriteLine("--------------------");

            // Boş giriş denemeleri
            loginService.Login("", "password");
            loginService.Login("admin", "");
            Console.WriteLine("--------------------");

            // Yeni kullanıcı ekleme denemesi
            loginService.AddUser("newuser", "newpass");
            loginService.ListUsers(); // Yeni kullanıcıyı görmek için listele
            loginService.Login("newuser", "newpass");
            Console.WriteLine("--------------------");

            // Mevcut kullanıcıyı tekrar ekleme denemesi
            loginService.AddUser("admin", "anotherpass");
            Console.WriteLine("--------------------");


            Console.WriteLine("\nÇıkmak için bir tuşa basın...");
            Console.ReadKey();
        }
    }
}

```

```markdown
# C# Basit Giriş (Login) Sistemi

Bu proje, temel bir kullanıcı giriş (login) sistemi oluşturmak için C# ile yazılmış basit bir örnektir. Kullanıcı doğrulama mantığını ve kullanıcı bilgilerini yönetmek için bir `LoginService` sınıfı içerir.

## Proje Yapısı

*   `User.cs`: Kullanıcı bilgilerini (kullanıcı adı ve şifre hash'i) temsil eden bir sınıf. Ayrıca şifreleri güvenli bir şekilde hash'lemek için yardımcı bir metod içerir.
*   `Login.cs` (veya `LoginService.cs`): Kullanıcı ekleme ve giriş doğrulama işlemlerini yöneten ana servis sınıfı. Örnek olarak, kullanıcıları bellekte tutan basit bir "veritabanı" (sözlük) kullanır.
*   `Program.cs`: `LoginService` sınıfının nasıl kullanılacağını gösteren bir konsol uygulaması örneği.

## Nasıl Çalışır?

1.  **`User.cs`**:
    *   Bir `User` nesnesi, `Username` ve `PasswordHash` özelliklerine sahiptir.
    *   `HashPassword(string password)` metodu, verilen düz metin şifreyi SHA256 kullanarak hash'ler. **UYARI:** Gerçek dünya uygulamalarında, daha güçlü ve tuzlama (salting) içeren algoritmalar (örn. BCrypt, Argon2) kullanılmalıdır. Bu örnek sadece temel bir anlayış sağlamak içindir.
    *   `VerifyPassword(string password)` metodu, kullanıcının girdiği şifrenin saklanan hash ile eşleşip eşleşmediğini kontrol eder.

2.  **`Login.cs` (`LoginService.cs`)**:
    *   `_users` adında bir `Dictionary<string, User>` kullanarak kullanıcı bilgilerini bellekte saklar. Uygulama her çalıştığında bu bilgiler sıfırlanır.
    *   `LoginService()` kurucusu, başlangıçta bazı örnek kullanıcılar (admin, user1) ekler.
    *   `AddUser(string username, string rawPassword)`: Yeni bir kullanıcı ekler. Şifreyi hash'leyip `_users` sözlüğüne kaydeder.
    *   `Login(string username, string password)`: Verilen kullanıcı adı ve şifre ile giriş yapmayı dener. Kullanıcı adı mevcutsa ve şifre doğruysa `true` döndürür, aksi takdirde `false`.
    *   `ListUsers()`: Kayıtlı tüm kullanıcı adlarını konsola yazdırır.

3.  **`Program.cs`**:
    *   Bir `LoginService` örneği oluşturur.
    *   Farklı giriş senaryolarını (başarılı, hatalı şifre, mevcut olmayan kullanıcı, boş alanlar) test eder.
    *   Yeni kullanıcı ekleme ve kullanıcıları listeleme gibi işlemleri gösterir.

## Kullanım

1.  Yukarıdaki C# kodunu (User.cs, Login.cs, Program.cs) ayrı dosyalara kaydedin veya aynı dosyaya `namespace LoginSystem` altında birleştirin.
2.  Bir C# konsol uygulaması projesi oluşturun (örn: Visual Studio'da "Console App" şablonu).
3.  Dosyaları projenize ekleyin.
4.  Uygulamayı derleyin ve çalıştırın. Konsol çıktısı, farklı giriş denemelerinin sonuçlarını gösterecektir.

### Örnek Çalıştırma

```
Doffa AI - Basit C# Login Sistemi
Kayıtlı Kullanıcılar:
- admin
- user1
--------------------
'admin' başarıyla giriş yaptı!
'user1' başarıyla giriş yaptı!
--------------------
Hatalı şifre.
'nonexistent' kullanıcı adı bulunamadı.
Hatalı şifre.
--------------------
Kullanıcı adı veya şifre boş bırakılamaz.
Kullanıcı adı veya şifre boş bırakılamaz.
--------------------
'newuser' kullanıcısı başarıyla eklendi.
Kayıtlı Kullanıcılar:
- admin
- user1
- newuser
'newuser' başarıyla giriş yaptı!
--------------------
Hata: 'admin' kullanıcı adı zaten mevcut.
--------------------

Çıkmak için bir tuşa basın...
```

## Geliştirme Notları ve Güvenlik Uyarıları

*   **Şifre Güvenliği**: Bu örnekteki şifre hash'leme yöntemi (SHA256), gerçek dünya uygulamaları için yeterince güvenli değildir. Kaba kuvvet saldırılarına ve gökkuşağı tablolarına karşı savunmasızdır. Gerçek uygulamalarda **BCrypt**, **Argon2** veya **PBKDF2** gibi tuzlama (salting) ve yavaş hash'leme algoritmaları kullanan kütüphaneleri tercih edin.
*   **Kullanıcı Depolama**: Kullanıcılar şu anda uygulamanın belleğinde saklanmaktadır. Uygulama her kapatılıp açıldığında kullanıcılar kaybolur. Gerçek bir uygulama için kullanıcı bilgilerini bir veritabanında (SQL Server, PostgreSQL, MySQL, SQLite vb.) veya güvenli bir dosya sisteminde kalıcı olarak saklamanız gerekir.
*   **Hata Yönetimi**: Hata yönetimi bu örnekte basittir (konsola yazdırma). Gerçek bir uygulamada daha sağlam hata işleme, loglama ve kullanıcıya uygun geri bildirim mekanizmaları olmalıdır.
*   **Yetkilendirme (Authorization)**: Bu proje yalnızca kimlik doğrulama (authentication) ile ilgilidir. Bir kullanıcının sisteme giriş yapabildiği anlamına gelir. Kullanıcının hangi kaynaklara erişebileceğini veya hangi işlemleri yapabileceğini belirleyen yetkilendirme (authorization) mekanizmaları ayrı olarak ele alınmalıdır.
*   **Kullanıcı Arayüzü**: Bu bir konsol uygulamasıdır. Web uygulaması (ASP.NET Core), masaüstü uygulaması (WPF, WinForms) veya mobil uygulama (Xamarin, MAUI) için bir kullanıcı arayüzü (UI) eklemeniz gerekebilir.
```