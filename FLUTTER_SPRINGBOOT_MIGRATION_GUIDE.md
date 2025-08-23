# 🚀 Python Flask → Flutter + Spring Boot 现代化架构迁移指南

**项目迁移**: 小红书风格社交平台现代化重构  
**迁移作者**: 王子大大  
**技术支持**: 基于Claude Code开发  
**创建日期**: 2025年8月23日  
**迁移目标**: 移动端原生应用 + 云原生后端API

## 📋 迁移概述

### 🎯 迁移目标
将现有的 Python Flask Web 项目完整迁移到现代化的移动端架构：
- **前端**: Flutter 原生移动应用（Android + iOS）
- **后端**: Spring Boot REST API 服务
- **部署**: Docker 容器化 + Kubernetes 编排
- **架构**: 前后端完全分离的云原生架构

### 🔄 技术栈革命性升级

| 维度 | 原技术栈 | 新技术栈 | 升级效果 |
|------|----------|----------|----------|
| **前端平台** | Web浏览器 | **Flutter移动应用** | 📱 原生体验 |
| **开发语言** | HTML/CSS/JS | **Dart** | 🎯 跨平台一致性 |
| **用户界面** | 响应式网页 | **Material Design 3** | 🎨 现代化UI |
| **状态管理** | 原生JS | **Provider/Bloc** | 🔧 专业状态管理 |
| **网络请求** | Fetch API | **Dio/HTTP** | 🚀 强大网络库 |
| **后端架构** | 单体Web应用 | **微服务API** | ⚡ 高性能可扩展 |
| **数据交互** | 服务端渲染 | **RESTful JSON** | 📡 标准API通信 |
| **认证方式** | Session Cookie | **JWT Token** | 🔐 现代认证 |
| **数据库层** | 原生SQL | **JPA/Hibernate ORM** | 🗄️ 对象映射 |
| **部署方式** | 单机部署 | **容器编排** | ☁️ 云原生架构 |

### 🎁 迁移后的显著优势

**用户体验升级：**
- 📱 真正的移动端原生体验（不是H5）
- ⚡ 60fps流畅动画和交互
- 📲 支持推送通知、相机、相册等原生功能
- 🔄 离线缓存和数据同步

**技术架构升级：**
- 🏗️ 前后端完全分离，独立开发部署
- 📈 支持高并发和横向扩展
- 🐳 Docker容器化 + K8s编排
- 🔧 微服务架构，便于功能扩展

**开发效率升级：**
- 🎯 Flutter热重载，秒级开发调试
- 🛠️ IntelliJ IDEA强大的Java开发支持
- 📊 Swagger自动API文档生成
- 🧪 完整的单元测试和集成测试

## 🎯 15天完整迁移时间线

### 第一阶段：环境搭建与学习（第1-3天）

#### 📅 第1天：开发环境配置
**上午：Java后端环境**
```bash
# 1. 安装 IntelliJ IDEA Ultimate
# 2. 配置 JDK 17+
java -version  # 验证Java版本

# 3. 配置 Maven 3.8+
mvn -version   # 验证Maven版本

# 4. 安装 Docker Desktop
docker --version
docker-compose --version
```

**下午：Flutter前端环境**
```bash
# 1. 安装 Flutter SDK
flutter --version

# 2. 安装 Android Studio
# 3. 配置 Android SDK 和模拟器
flutter doctor  # 检查环境配置

# 4. 安装 VS Code + Flutter插件（可选）
```

#### 📅 第2天：技术栈学习
**上午：Spring Boot基础**
- Spring Boot核心概念和注解
- RESTful API设计原则
- Spring Data JPA使用
- Spring Security JWT配置

**下午：Flutter基础**
- Dart语言基础语法
- Flutter Widget体系
- StatefulWidget vs StatelessWidget
- 网络请求和JSON解析

#### 📅 第3天：项目结构设计
**设计前后端项目结构：**

**后端项目结构：**
```
xhs-api/
├── src/main/java/com/xhs/
│   ├── XhsApplication.java
│   ├── config/
│   │   ├── SecurityConfig.java
│   │   ├── CorsConfig.java
│   │   └── SwaggerConfig.java
│   ├── controller/
│   │   ├── AuthController.java
│   │   ├── PostController.java
│   │   ├── CommentController.java
│   │   └── UserController.java
│   ├── service/
│   │   ├── AuthService.java
│   │   ├── PostService.java
│   │   ├── CommentService.java
│   │   └── UserService.java
│   ├── repository/
│   │   ├── UserRepository.java
│   │   ├── PostRepository.java
│   │   └── CommentRepository.java
│   ├── entity/
│   │   ├── User.java
│   │   ├── Post.java
│   │   ├── Comment.java
│   │   └── CommentLike.java
│   ├── dto/
│   │   ├── request/
│   │   └── response/
│   └── util/
│       ├── JwtUtil.java
│       └── ResponseUtil.java
├── src/main/resources/
│   ├── application.yml
│   └── application-prod.yml
├── Dockerfile
├── docker-compose.yml
└── pom.xml
```

**前端项目结构：**
```
xhs_app/
├── lib/
│   ├── main.dart
│   ├── app.dart
│   ├── screens/
│   │   ├── auth/
│   │   │   ├── login_screen.dart
│   │   │   └── register_screen.dart
│   │   ├── feed/
│   │   │   ├── feed_screen.dart
│   │   │   └── post_detail_screen.dart
│   │   ├── profile/
│   │   │   ├── profile_screen.dart
│   │   │   └── settings_screen.dart
│   │   └── common/
│   │       └── splash_screen.dart
│   ├── widgets/
│   │   ├── common/
│   │   ├── post/
│   │   └── comment/
│   ├── models/
│   │   ├── user.dart
│   │   ├── post.dart
│   │   └── comment.dart
│   ├── services/
│   │   ├── api_service.dart
│   │   ├── auth_service.dart
│   │   └── storage_service.dart
│   ├── providers/
│   │   ├── auth_provider.dart
│   │   ├── post_provider.dart
│   │   └── theme_provider.dart
│   ├── utils/
│   │   ├── constants.dart
│   │   ├── colors.dart
│   │   └── helpers.dart
│   └── config/
│       └── app_config.dart
├── assets/
│   ├── images/
│   └── fonts/
├── android/
├── ios/
├── pubspec.yaml
└── Dockerfile
```

### 第二阶段：后端API开发（第4-8天）

#### 📅 第4天：数据库层和实体类

**创建 Spring Boot 项目：**
```xml
<!-- pom.xml 关键依赖 -->
<dependencies>
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-web</artifactId>
    </dependency>
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-data-jpa</artifactId>
    </dependency>
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-security</artifactId>
    </dependency>
    <dependency>
        <groupId>mysql</groupId>
        <artifactId>mysql-connector-java</artifactId>
    </dependency>
    <dependency>
        <groupId>io.jsonwebtoken</groupId>
        <artifactId>jjwt-api</artifactId>
        <version>0.11.5</version>
    </dependency>
    <dependency>
        <groupId>org.springdoc</groupId>
        <artifactId>springdoc-openapi-starter-webmvc-ui</artifactId>
        <version>2.2.0</version>
    </dependency>
</dependencies>
```

**用户实体类：**
```java
@Entity
@Table(name = "users")
@Data
@NoArgsConstructor
@AllArgsConstructor
public class User {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    @Column(unique = true, nullable = false)
    private String username;
    
    @Column(unique = true, nullable = false)
    private String email;
    
    @Column(name = "phone_number")
    private String phoneNumber;
    
    @Column(name = "password_hash", nullable = false)
    private String passwordHash;
    
    @Column(name = "created_at")
    private LocalDateTime createdAt;
    
    @Column(name = "avatar_url")
    private String avatarUrl;
    
    @Column(name = "bio")
    private String bio;
    
    @Column(name = "followers_count", columnDefinition = "INT DEFAULT 0")
    private Integer followersCount = 0;
    
    @Column(name = "following_count", columnDefinition = "INT DEFAULT 0")
    private Integer followingCount = 0;
    
    @OneToMany(mappedBy = "user", cascade = CascadeType.ALL, fetch = FetchType.LAZY)
    private List<Post> posts;
    
    @PrePersist
    protected void onCreate() {
        createdAt = LocalDateTime.now();
    }
}
```

**文章实体类：**
```java
@Entity
@Table(name = "posts")
@Data
@NoArgsConstructor
@AllArgsConstructor
public class Post {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "user_id", nullable = false)
    private User user;
    
    @Column(columnDefinition = "TEXT")
    private String content;
    
    @Column(name = "image_urls", columnDefinition = "JSON")
    private String imageUrls; // JSON存储图片URL数组
    
    @Column(name = "created_at")
    private LocalDateTime createdAt;
    
    @Column(name = "views_count", columnDefinition = "INT DEFAULT 0")
    private Integer viewsCount = 0;
    
    @Column(name = "likes_count", columnDefinition = "INT DEFAULT 0")
    private Integer likesCount = 0;
    
    @Column(name = "comments_count", columnDefinition = "INT DEFAULT 0")
    private Integer commentsCount = 0;
    
    @OneToMany(mappedBy = "post", cascade = CascadeType.ALL, fetch = FetchType.LAZY)
    private List<Comment> comments;
    
    @PrePersist
    protected void onCreate() {
        createdAt = LocalDateTime.now();
    }
}
```

**评论实体类：**
```java
@Entity
@Table(name = "comments")
@Data
@NoArgsConstructor
@AllArgsConstructor
public class Comment {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "post_id", nullable = false)
    private Post post;
    
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "user_id", nullable = false)
    private User user;
    
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "parent_id")
    private Comment parent;
    
    @Column(columnDefinition = "TEXT")
    private String content;
    
    @Column(name = "created_at")
    private LocalDateTime createdAt;
    
    @Column(name = "likes_count", columnDefinition = "INT DEFAULT 0")
    private Integer likesCount = 0;
    
    @OneToMany(mappedBy = "parent", cascade = CascadeType.ALL, fetch = FetchType.LAZY)
    private List<Comment> replies;
    
    @PrePersist
    protected void onCreate() {
        createdAt = LocalDateTime.now();
    }
}
```

#### 📅 第5天：Repository 和 Service 层

**用户Repository：**
```java
@Repository
public interface UserRepository extends JpaRepository<User, Long> {
    Optional<User> findByUsername(String username);
    Optional<User> findByEmail(String email);
    Optional<User> findByPhoneNumber(String phoneNumber);
    boolean existsByUsername(String username);
    boolean existsByEmail(String email);
    
    @Query("SELECT u FROM User u WHERE u.username LIKE %:keyword% OR u.email LIKE %:keyword%")
    Page<User> searchUsers(@Param("keyword") String keyword, Pageable pageable);
}
```

**文章Repository：**
```java
@Repository
public interface PostRepository extends JpaRepository<Post, Long> {
    Page<Post> findAllByOrderByCreatedAtDesc(Pageable pageable);
    Page<Post> findByUserOrderByCreatedAtDesc(User user, Pageable pageable);
    
    @Query("SELECT p FROM Post p WHERE p.content LIKE %:keyword% ORDER BY p.createdAt DESC")
    Page<Post> searchPosts(@Param("keyword") String keyword, Pageable pageable);
    
    @Modifying
    @Query("UPDATE Post p SET p.viewsCount = p.viewsCount + 1 WHERE p.id = :postId")
    void incrementViewsCount(@Param("postId") Long postId);
    
    @Modifying
    @Query("UPDATE Post p SET p.likesCount = p.likesCount + :increment WHERE p.id = :postId")
    void updateLikesCount(@Param("postId") Long postId, @Param("increment") int increment);
}
```

**用户Service：**
```java
@Service
@Transactional
public class UserService {
    
    @Autowired
    private UserRepository userRepository;
    
    @Autowired
    private PasswordEncoder passwordEncoder;
    
    public UserResponseDto getUserProfile(Long userId) {
        User user = userRepository.findById(userId)
            .orElseThrow(() -> new EntityNotFoundException("User not found"));
        return convertToResponseDto(user);
    }
    
    public UserResponseDto updateUserProfile(Long userId, UpdateUserRequestDto request) {
        User user = userRepository.findById(userId)
            .orElseThrow(() -> new EntityNotFoundException("User not found"));
            
        if (request.getBio() != null) {
            user.setBio(request.getBio());
        }
        if (request.getAvatarUrl() != null) {
            user.setAvatarUrl(request.getAvatarUrl());
        }
        
        User saved = userRepository.save(user);
        return convertToResponseDto(saved);
    }
    
    public Page<UserResponseDto> searchUsers(String keyword, Pageable pageable) {
        return userRepository.searchUsers(keyword, pageable)
            .map(this::convertToResponseDto);
    }
    
    private UserResponseDto convertToResponseDto(User user) {
        return UserResponseDto.builder()
            .id(user.getId())
            .username(user.getUsername())
            .email(user.getEmail())
            .avatarUrl(user.getAvatarUrl())
            .bio(user.getBio())
            .followersCount(user.getFollowersCount())
            .followingCount(user.getFollowingCount())
            .createdAt(user.getCreatedAt())
            .build();
    }
}
```

#### 📅 第6天：认证和安全配置

**JWT工具类：**
```java
@Component
public class JwtUtil {
    
    @Value("${app.jwt.secret}")
    private String jwtSecret;
    
    @Value("${app.jwt.expiration}")
    private int jwtExpirationMs;
    
    public String generateJwtToken(String username) {
        return Jwts.builder()
            .setSubject(username)
            .setIssuedAt(new Date())
            .setExpiration(new Date((new Date()).getTime() + jwtExpirationMs))
            .signWith(SignatureAlgorithm.HS512, jwtSecret)
            .compact();
    }
    
    public String getUsernameFromJwtToken(String token) {
        return Jwts.parser()
            .setSigningKey(jwtSecret)
            .parseClaimsJws(token)
            .getBody()
            .getSubject();
    }
    
    public boolean validateJwtToken(String authToken) {
        try {
            Jwts.parser().setSigningKey(jwtSecret).parseClaimsJws(authToken);
            return true;
        } catch (JwtException | IllegalArgumentException e) {
            logger.error("Invalid JWT token: {}", e.getMessage());
        }
        return false;
    }
}
```

**认证Service：**
```java
@Service
@Transactional
public class AuthService {
    
    @Autowired
    private UserRepository userRepository;
    
    @Autowired
    private PasswordEncoder passwordEncoder;
    
    @Autowired
    private JwtUtil jwtUtil;
    
    public LoginResponseDto login(LoginRequestDto request) {
        User user = userRepository.findByUsername(request.getUsername())
            .orElseThrow(() -> new BadCredentialsException("Invalid username or password"));
            
        if (!passwordEncoder.matches(request.getPassword(), user.getPasswordHash())) {
            throw new BadCredentialsException("Invalid username or password");
        }
        
        String jwt = jwtUtil.generateJwtToken(user.getUsername());
        
        return LoginResponseDto.builder()
            .token(jwt)
            .userId(user.getId())
            .username(user.getUsername())
            .email(user.getEmail())
            .avatarUrl(user.getAvatarUrl())
            .build();
    }
    
    public RegisterResponseDto register(RegisterRequestDto request) {
        if (userRepository.existsByUsername(request.getUsername())) {
            throw new DuplicateKeyException("Username is already taken");
        }
        
        if (userRepository.existsByEmail(request.getEmail())) {
            throw new DuplicateKeyException("Email is already in use");
        }
        
        User user = new User();
        user.setUsername(request.getUsername());
        user.setEmail(request.getEmail());
        user.setPasswordHash(passwordEncoder.encode(request.getPassword()));
        user.setPhoneNumber(request.getPhoneNumber());
        
        User saved = userRepository.save(user);
        String jwt = jwtUtil.generateJwtToken(saved.getUsername());
        
        return RegisterResponseDto.builder()
            .token(jwt)
            .userId(saved.getId())
            .username(saved.getUsername())
            .email(saved.getEmail())
            .message("Registration successful")
            .build();
    }
}
```

#### 📅 第7天：REST API 控制器

**认证控制器：**
```java
@RestController
@RequestMapping("/api/auth")
@CrossOrigin(origins = "*", maxAge = 3600)
public class AuthController {
    
    @Autowired
    private AuthService authService;
    
    @PostMapping("/login")
    public ResponseEntity<ApiResponse<LoginResponseDto>> login(@Valid @RequestBody LoginRequestDto request) {
        try {
            LoginResponseDto response = authService.login(request);
            return ResponseEntity.ok(ApiResponse.success("Login successful", response));
        } catch (BadCredentialsException e) {
            return ResponseEntity.badRequest()
                .body(ApiResponse.error("Invalid username or password"));
        }
    }
    
    @PostMapping("/register")
    public ResponseEntity<ApiResponse<RegisterResponseDto>> register(@Valid @RequestBody RegisterRequestDto request) {
        try {
            RegisterResponseDto response = authService.register(request);
            return ResponseEntity.ok(ApiResponse.success("Registration successful", response));
        } catch (DuplicateKeyException e) {
            return ResponseEntity.badRequest()
                .body(ApiResponse.error(e.getMessage()));
        }
    }
    
    @PostMapping("/logout")
    @PreAuthorize("hasRole('USER')")
    public ResponseEntity<ApiResponse<String>> logout() {
        // JWT是无状态的，客户端删除token即可
        return ResponseEntity.ok(ApiResponse.success("Logout successful", null));
    }
}
```

**文章控制器：**
```java
@RestController
@RequestMapping("/api/posts")
@CrossOrigin(origins = "*", maxAge = 3600)
public class PostController {
    
    @Autowired
    private PostService postService;
    
    @GetMapping("/feed")
    public ResponseEntity<ApiResponse<Page<PostResponseDto>>> getFeed(
            @RequestParam(defaultValue = "0") int page,
            @RequestParam(defaultValue = "10") int size) {
        
        Pageable pageable = PageRequest.of(page, size);
        Page<PostResponseDto> posts = postService.getFeedPosts(pageable);
        
        return ResponseEntity.ok(ApiResponse.success("Feed loaded", posts));
    }
    
    @GetMapping("/{postId}")
    public ResponseEntity<ApiResponse<PostDetailResponseDto>> getPost(@PathVariable Long postId) {
        PostDetailResponseDto post = postService.getPostDetail(postId);
        return ResponseEntity.ok(ApiResponse.success("Post loaded", post));
    }
    
    @PostMapping
    @PreAuthorize("hasRole('USER')")
    public ResponseEntity<ApiResponse<PostResponseDto>> createPost(
            @Valid @RequestBody CreatePostRequestDto request,
            Authentication authentication) {
        
        String username = authentication.getName();
        PostResponseDto post = postService.createPost(username, request);
        
        return ResponseEntity.status(HttpStatus.CREATED)
            .body(ApiResponse.success("Post created", post));
    }
    
    @PostMapping("/{postId}/like")
    @PreAuthorize("hasRole('USER')")
    public ResponseEntity<ApiResponse<LikeResponseDto>> toggleLike(
            @PathVariable Long postId,
            Authentication authentication) {
        
        String username = authentication.getName();
        LikeResponseDto response = postService.togglePostLike(postId, username);
        
        return ResponseEntity.ok(ApiResponse.success("Like toggled", response));
    }
    
    @GetMapping("/search")
    public ResponseEntity<ApiResponse<Page<PostResponseDto>>> searchPosts(
            @RequestParam String keyword,
            @RequestParam(defaultValue = "0") int page,
            @RequestParam(defaultValue = "10") int size) {
        
        Pageable pageable = PageRequest.of(page, size);
        Page<PostResponseDto> posts = postService.searchPosts(keyword, pageable);
        
        return ResponseEntity.ok(ApiResponse.success("Search results", posts));
    }
}
```

#### 📅 第8天：配置文件和Swagger文档

**application.yml 配置：**
```yaml
spring:
  application:
    name: xhs-api
  
  datasource:
    url: jdbc:mysql://192.168.10.102:3306/test20250810?useUnicode=true&characterEncoding=utf8&serverTimezone=Asia/Shanghai&useSSL=false
    username: root
    password: 123456
    driver-class-name: com.mysql.cj.jdbc.Driver
    
  jpa:
    hibernate:
      ddl-auto: update
    show-sql: false
    properties:
      hibernate:
        dialect: org.hibernate.dialect.MySQL8Dialect
        format_sql: true
    open-in-view: false
    
  servlet:
    multipart:
      max-file-size: 10MB
      max-request-size: 50MB

server:
  port: 8080

app:
  jwt:
    secret: xhsSecretKey2025Wang
    expiration: 86400000 # 24小时

logging:
  level:
    com.xhs: DEBUG
    org.springframework.security: DEBUG

---
spring:
  config:
    activate:
      on-profile: prod
      
  datasource:
    url: jdbc:mysql://云服务器IP:3306/xhs_prod?useUnicode=true&characterEncoding=utf8&serverTimezone=Asia/Shanghai&useSSL=true
    username: ${DB_USERNAME}
    password: ${DB_PASSWORD}
    
  jpa:
    show-sql: false
    
server:
  port: 8080

logging:
  level:
    root: WARN
    com.xhs: INFO
```

**Swagger配置：**
```java
@Configuration
@EnableSwagger2
public class SwaggerConfig {

    @Bean
    public OpenAPI customOpenAPI() {
        return new OpenAPI()
            .info(new Info()
                .title("小红书风格社交平台 API")
                .version("1.0.0")
                .description("基于Spring Boot的REST API文档")
                .contact(new Contact()
                    .name("王子大大")
                    .email("contact@example.com")))
            .addSecurityItem(new SecurityRequirement().addList("JWT"))
            .components(new Components()
                .addSecuritySchemes("JWT", new SecurityScheme()
                    .type(SecurityScheme.Type.HTTP)
                    .scheme("bearer")
                    .bearerFormat("JWT")
                    .description("JWT Token Authentication")));
    }
}
```

### 第三阶段：Flutter前端开发（第9-13天）

#### 📅 第9天：Flutter项目初始化和基础配置

**创建Flutter项目：**
```bash
flutter create xhs_app
cd xhs_app

# 添加必要依赖到 pubspec.yaml
```

**pubspec.yaml 依赖配置：**
```yaml
name: xhs_app
description: 小红书风格社交平台移动应用

publish_to: 'none'

version: 1.0.0+1

environment:
  sdk: '>=3.0.0 <4.0.0'

dependencies:
  flutter:
    sdk: flutter
  
  # 状态管理
  provider: ^6.0.5
  
  # 网络请求
  dio: ^5.3.2
  
  # 本地存储
  shared_preferences: ^2.2.2
  hive: ^2.2.3
  hive_flutter: ^1.1.0
  
  # UI组件
  cached_network_image: ^3.3.0
  flutter_staggered_grid_view: ^0.7.0
  pull_to_refresh: ^2.0.0
  
  # 图片处理
  image_picker: ^1.0.4
  photo_view: ^0.14.0
  
  # 工具类
  intl: ^0.18.1
  timeago: ^3.4.0
  
  # 路由
  go_router: ^12.1.1
  
  # JSON序列化
  json_annotation: ^4.8.1

dev_dependencies:
  flutter_test:
    sdk: flutter
  flutter_lints: ^3.0.0
  build_runner: ^2.4.7
  json_serializable: ^6.7.1
  hive_generator: ^2.0.1

flutter:
  uses-material-design: true
  
  assets:
    - assets/images/
    - assets/fonts/
    
  fonts:
    - family: PingFang
      fonts:
        - asset: assets/fonts/PingFang-Regular.ttf
        - asset: assets/fonts/PingFang-Medium.ttf
          weight: 500
        - asset: assets/fonts/PingFang-Bold.ttf
          weight: 700
```

**应用主题配置：**
```dart
// lib/config/app_theme.dart
import 'package:flutter/material.dart';

class AppTheme {
  // 小红书经典色彩
  static const Color primaryRed = Color(0xFFfe2c54);
  static const Color backgroundGray = Color(0xFFf8f8f8);
  static const Color textPrimary = Color(0xFF333333);
  static const Color textSecondary = Color(0xFF666666);
  static const Color textTertiary = Color(0xFF999999);
  static const Color borderColor = Color(0xFFeeeeee);
  
  static ThemeData lightTheme = ThemeData(
    useMaterial3: true,
    primarySwatch: createMaterialColor(primaryRed),
    primaryColor: primaryRed,
    scaffoldBackgroundColor: backgroundGray,
    
    appBarTheme: const AppBarTheme(
      backgroundColor: Colors.white,
      foregroundColor: textPrimary,
      elevation: 0,
      centerTitle: true,
      titleTextStyle: TextStyle(
        color: textPrimary,
        fontSize: 18,
        fontWeight: FontWeight.w600,
        fontFamily: 'PingFang',
      ),
    ),
    
    textTheme: const TextTheme(
      headlineLarge: TextStyle(
        color: textPrimary,
        fontSize: 24,
        fontWeight: FontWeight.bold,
        fontFamily: 'PingFang',
      ),
      headlineMedium: TextStyle(
        color: textPrimary,
        fontSize: 20,
        fontWeight: FontWeight.w600,
        fontFamily: 'PingFang',
      ),
      titleLarge: TextStyle(
        color: textPrimary,
        fontSize: 18,
        fontWeight: FontWeight.w600,
        fontFamily: 'PingFang',
      ),
      bodyLarge: TextStyle(
        color: textPrimary,
        fontSize: 16,
        fontFamily: 'PingFang',
      ),
      bodyMedium: TextStyle(
        color: textSecondary,
        fontSize: 14,
        fontFamily: 'PingFang',
      ),
      bodySmall: TextStyle(
        color: textTertiary,
        fontSize: 12,
        fontFamily: 'PingFang',
      ),
    ),
    
    elevatedButtonTheme: ElevatedButtonThemeData(
      style: ElevatedButton.styleFrom(
        backgroundColor: primaryRed,
        foregroundColor: Colors.white,
        elevation: 0,
        padding: const EdgeInsets.symmetric(horizontal: 24, vertical: 12),
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(20),
        ),
        textStyle: const TextStyle(
          fontSize: 16,
          fontWeight: FontWeight.w600,
          fontFamily: 'PingFang',
        ),
      ),
    ),
    
    inputDecorationTheme: InputDecorationTheme(
      filled: true,
      fillColor: Colors.white,
      contentPadding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
      border: OutlineInputBorder(
        borderRadius: BorderRadius.circular(8),
        borderSide: const BorderSide(color: borderColor),
      ),
      enabledBorder: OutlineInputBorder(
        borderRadius: BorderRadius.circular(8),
        borderSide: const BorderSide(color: borderColor),
      ),
      focusedBorder: OutlineInputBorder(
        borderRadius: BorderRadius.circular(8),
        borderSide: const BorderSide(color: primaryRed, width: 2),
      ),
    ),
  );
  
  static MaterialColor createMaterialColor(Color color) {
    List strengths = <double>[.05];
    Map<int, Color> swatch = {};
    final int r = color.red, g = color.green, b = color.blue;

    for (int i = 1; i < 10; i++) {
      strengths.add(0.1 * i);
    }
    
    for (double strength in strengths) {
      final double ds = 0.5 - strength;
      swatch[(strength * 1000).round()] = Color.fromRGBO(
        r + ((ds < 0 ? r : (255 - r)) * ds).round(),
        g + ((ds < 0 ? g : (255 - g)) * ds).round(),
        b + ((ds < 0 ? b : (255 - b)) * ds).round(),
        1,
      );
    }
    return MaterialColor(color.value, swatch);
  }
}
```

#### 📅 第10天：数据模型和网络层

**用户模型：**
```dart
// lib/models/user.dart
import 'package:json_annotation/json_annotation.dart';

part 'user.g.dart';

@JsonSerializable()
class User {
  final int id;
  final String username;
  final String email;
  @JsonKey(name: 'avatar_url')
  final String? avatarUrl;
  final String? bio;
  @JsonKey(name: 'followers_count')
  final int followersCount;
  @JsonKey(name: 'following_count')
  final int followingCount;
  @JsonKey(name: 'created_at')
  final DateTime createdAt;

  const User({
    required this.id,
    required this.username,
    required this.email,
    this.avatarUrl,
    this.bio,
    required this.followersCount,
    required this.followingCount,
    required this.createdAt,
  });

  factory User.fromJson(Map<String, dynamic> json) => _$UserFromJson(json);
  Map<String, dynamic> toJson() => _$UserToJson(this);
  
  String get displayName => username;
  
  String get avatarText => username.isNotEmpty 
      ? username[0].toUpperCase() 
      : 'U';
      
  Color get avatarColor {
    // 基于用户名生成稳定的头像颜色
    final hash = username.hashCode;
    final colors = [
      Colors.red[400]!,
      Colors.pink[400]!,
      Colors.purple[400]!,
      Colors.blue[400]!,
      Colors.teal[400]!,
      Colors.green[400]!,
      Colors.orange[400]!,
    ];
    return colors[hash.abs() % colors.length];
  }
}
```

**文章模型：**
```dart
// lib/models/post.dart
import 'package:json_annotation/json_annotation.dart';
import 'user.dart';
import 'comment.dart';

part 'post.g.dart';

@JsonSerializable()
class Post {
  final int id;
  final User user;
  final String content;
  @JsonKey(name: 'image_urls')
  final List<String>? imageUrls;
  @JsonKey(name: 'created_at')
  final DateTime createdAt;
  @JsonKey(name: 'views_count')
  final int viewsCount;
  @JsonKey(name: 'likes_count')
  final int likesCount;
  @JsonKey(name: 'comments_count')
  final int commentsCount;
  @JsonKey(name: 'is_liked')
  final bool isLiked;
  final List<Comment>? comments;

  const Post({
    required this.id,
    required this.user,
    required this.content,
    this.imageUrls,
    required this.createdAt,
    required this.viewsCount,
    required this.likesCount,
    required this.commentsCount,
    required this.isLiked,
    this.comments,
  });

  factory Post.fromJson(Map<String, dynamic> json) => _$PostFromJson(json);
  Map<String, dynamic> toJson() => _$PostToJson(this);
  
  String get timeAgo {
    final now = DateTime.now();
    final difference = now.difference(createdAt);
    
    if (difference.inDays > 0) {
      return '${difference.inDays}天前';
    } else if (difference.inHours > 0) {
      return '${difference.inHours}小时前';
    } else if (difference.inMinutes > 0) {
      return '${difference.inMinutes}分钟前';
    } else {
      return '刚刚';
    }
  }
  
  bool get hasImages => imageUrls != null && imageUrls!.isNotEmpty;
  
  Post copyWith({
    int? likesCount,
    bool? isLiked,
    int? commentsCount,
    List<Comment>? comments,
  }) {
    return Post(
      id: id,
      user: user,
      content: content,
      imageUrls: imageUrls,
      createdAt: createdAt,
      viewsCount: viewsCount,
      likesCount: likesCount ?? this.likesCount,
      commentsCount: commentsCount ?? this.commentsCount,
      isLiked: isLiked ?? this.isLiked,
      comments: comments ?? this.comments,
    );
  }
}
```

**API服务层：**
```dart
// lib/services/api_service.dart
import 'package:dio/dio.dart';
import 'package:shared_preferences/shared_preferences.dart';

class ApiService {
  static const String baseUrl = 'http://192.168.10.102:8080/api';
  static const String prodUrl = 'https://your-domain.com/api';
  
  late Dio _dio;
  String? _token;

  ApiService() {
    _dio = Dio(BaseOptions(
      baseUrl: baseUrl, // 开发环境使用本地地址
      connectTimeout: const Duration(seconds: 10),
      receiveTimeout: const Duration(seconds: 10),
    ));
    
    // 请求拦截器
    _dio.interceptors.add(InterceptorsWrapper(
      onRequest: (options, handler) async {
        if (_token != null) {
          options.headers['Authorization'] = 'Bearer $_token';
        }
        options.headers['Content-Type'] = 'application/json';
        handler.next(options);
      },
      onResponse: (response, handler) {
        handler.next(response);
      },
      onError: (error, handler) {
        _handleError(error);
        handler.next(error);
      },
    ));
    
    _loadToken();
  }
  
  Future<void> _loadToken() async {
    final prefs = await SharedPreferences.getInstance();
    _token = prefs.getString('auth_token');
  }
  
  Future<void> setToken(String token) async {
    _token = token;
    final prefs = await SharedPreferences.getInstance();
    await prefs.setString('auth_token', token);
  }
  
  Future<void> clearToken() async {
    _token = null;
    final prefs = await SharedPreferences.getInstance();
    await prefs.remove('auth_token');
  }
  
  void _handleError(DioException error) {
    switch (error.type) {
      case DioExceptionType.connectionTimeout:
      case DioExceptionType.receiveTimeout:
        throw ApiException('连接超时，请检查网络连接');
      case DioExceptionType.badResponse:
        final statusCode = error.response?.statusCode;
        final message = error.response?.data['message'] ?? '服务器错误';
        if (statusCode == 401) {
          clearToken();
          throw ApiException('登录已过期，请重新登录');
        }
        throw ApiException(message);
      default:
        throw ApiException('网络错误，请稍后重试');
    }
  }

  // 认证相关API
  Future<Map<String, dynamic>> login(String username, String password) async {
    try {
      final response = await _dio.post('/auth/login', data: {
        'username': username,
        'password': password,
      });
      
      final data = response.data['data'];
      if (data['token'] != null) {
        await setToken(data['token']);
      }
      
      return data;
    } on DioException catch (e) {
      throw ApiException(e.response?.data['message'] ?? '登录失败');
    }
  }
  
  Future<Map<String, dynamic>> register({
    required String username,
    required String email,
    required String password,
    String? phoneNumber,
  }) async {
    try {
      final response = await _dio.post('/auth/register', data: {
        'username': username,
        'email': email,
        'password': password,
        'phoneNumber': phoneNumber,
      });
      
      final data = response.data['data'];
      if (data['token'] != null) {
        await setToken(data['token']);
      }
      
      return data;
    } on DioException catch (e) {
      throw ApiException(e.response?.data['message'] ?? '注册失败');
    }
  }

  // 文章相关API
  Future<Map<String, dynamic>> getFeedPosts({
    int page = 0,
    int size = 10,
  }) async {
    try {
      final response = await _dio.get('/posts/feed', queryParameters: {
        'page': page,
        'size': size,
      });
      return response.data['data'];
    } on DioException catch (e) {
      throw ApiException(e.response?.data['message'] ?? '加载失败');
    }
  }
  
  Future<Map<String, dynamic>> createPost({
    required String content,
    List<String>? imageUrls,
  }) async {
    try {
      final response = await _dio.post('/posts', data: {
        'content': content,
        'imageUrls': imageUrls,
      });
      return response.data['data'];
    } on DioException catch (e) {
      throw ApiException(e.response?.data['message'] ?? '发布失败');
    }
  }
  
  Future<Map<String, dynamic>> togglePostLike(int postId) async {
    try {
      final response = await _dio.post('/posts/$postId/like');
      return response.data['data'];
    } on DioException catch (e) {
      throw ApiException(e.response?.data['message'] ?? '操作失败');
    }
  }
}

class ApiException implements Exception {
  final String message;
  ApiException(this.message);
  
  @override
  String toString() => message;
}
```

#### 📅 第11天：状态管理和Provider

**认证Provider：**
```dart
// lib/providers/auth_provider.dart
import 'package:flutter/material.dart';
import 'package:shared_preferences/shared_preferences.dart';
import '../models/user.dart';
import '../services/api_service.dart';

class AuthProvider with ChangeNotifier {
  final ApiService _apiService = ApiService();
  
  User? _currentUser;
  bool _isLoggedIn = false;
  bool _isLoading = false;
  String? _errorMessage;

  User? get currentUser => _currentUser;
  bool get isLoggedIn => _isLoggedIn;
  bool get isLoading => _isLoading;
  String? get errorMessage => _errorMessage;

  Future<void> checkAuthStatus() async {
    _isLoading = true;
    notifyListeners();

    try {
      final prefs = await SharedPreferences.getInstance();
      final token = prefs.getString('auth_token');
      final userData = prefs.getString('user_data');

      if (token != null && userData != null) {
        _currentUser = User.fromJson(jsonDecode(userData));
        _isLoggedIn = true;
        await _apiService.setToken(token);
      }
    } catch (e) {
      await logout();
    } finally {
      _isLoading = false;
      notifyListeners();
    }
  }

  Future<bool> login(String username, String password) async {
    _isLoading = true;
    _errorMessage = null;
    notifyListeners();

    try {
      final response = await _apiService.login(username, password);
      
      _currentUser = User.fromJson(response);
      _isLoggedIn = true;
      
      // 保存用户数据
      final prefs = await SharedPreferences.getInstance();
      await prefs.setString('user_data', jsonEncode(response));
      
      _isLoading = false;
      notifyListeners();
      return true;
    } catch (e) {
      _errorMessage = e.toString();
      _isLoading = false;
      notifyListeners();
      return false;
    }
  }

  Future<bool> register({
    required String username,
    required String email,
    required String password,
    String? phoneNumber,
  }) async {
    _isLoading = true;
    _errorMessage = null;
    notifyListeners();

    try {
      final response = await _apiService.register(
        username: username,
        email: email,
        password: password,
        phoneNumber: phoneNumber,
      );
      
      _currentUser = User.fromJson(response);
      _isLoggedIn = true;
      
      // 保存用户数据
      final prefs = await SharedPreferences.getInstance();
      await prefs.setString('user_data', jsonEncode(response));
      
      _isLoading = false;
      notifyListeners();
      return true;
    } catch (e) {
      _errorMessage = e.toString();
      _isLoading = false;
      notifyListeners();
      return false;
    }
  }

  Future<void> logout() async {
    _currentUser = null;
    _isLoggedIn = false;
    
    await _apiService.clearToken();
    final prefs = await SharedPreferences.getInstance();
    await prefs.remove('user_data');
    
    notifyListeners();
  }

  void clearError() {
    _errorMessage = null;
    notifyListeners();
  }
}
```

**文章Provider：**
```dart
// lib/providers/post_provider.dart
import 'package:flutter/material.dart';
import '../models/post.dart';
import '../services/api_service.dart';

class PostProvider with ChangeNotifier {
  final ApiService _apiService = ApiService();
  
  List<Post> _posts = [];
  bool _isLoading = false;
  bool _hasMore = true;
  int _currentPage = 0;
  String? _errorMessage;

  List<Post> get posts => _posts;
  bool get isLoading => _isLoading;
  bool get hasMore => _hasMore;
  String? get errorMessage => _errorMessage;

  Future<void> loadFeedPosts({bool refresh = false}) async {
    if (refresh) {
      _currentPage = 0;
      _posts.clear();
      _hasMore = true;
    }

    if (_isLoading || !_hasMore) return;

    _isLoading = true;
    _errorMessage = null;
    notifyListeners();

    try {
      final response = await _apiService.getFeedPosts(
        page: _currentPage,
        size: 10,
      );

      final List<dynamic> postData = response['content'];
      final newPosts = postData.map((json) => Post.fromJson(json)).toList();
      
      if (refresh) {
        _posts = newPosts;
      } else {
        _posts.addAll(newPosts);
      }
      
      _hasMore = !response['last'];
      _currentPage++;
    } catch (e) {
      _errorMessage = e.toString();
    } finally {
      _isLoading = false;
      notifyListeners();
    }
  }

  Future<bool> createPost(String content, {List<String>? imageUrls}) async {
    try {
      final response = await _apiService.createPost(
        content: content,
        imageUrls: imageUrls,
      );
      
      final newPost = Post.fromJson(response);
      _posts.insert(0, newPost);
      notifyListeners();
      return true;
    } catch (e) {
      _errorMessage = e.toString();
      notifyListeners();
      return false;
    }
  }

  Future<void> toggleLike(int postId) async {
    try {
      final response = await _apiService.togglePostLike(postId);
      
      final postIndex = _posts.indexWhere((post) => post.id == postId);
      if (postIndex != -1) {
        final post = _posts[postIndex];
        _posts[postIndex] = post.copyWith(
          isLiked: response['liked'],
          likesCount: response['likesCount'],
        );
        notifyListeners();
      }
    } catch (e) {
      _errorMessage = e.toString();
      notifyListeners();
    }
  }

  void clearError() {
    _errorMessage = null;
    notifyListeners();
  }
}
```

#### 📅 第12天：核心页面UI实现

**登录页面：**
```dart
// lib/screens/auth/login_screen.dart
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../../providers/auth_provider.dart';
import '../../config/app_theme.dart';
import 'register_screen.dart';
import '../main_navigation.dart';

class LoginScreen extends StatefulWidget {
  const LoginScreen({super.key});

  @override
  State<LoginScreen> createState() => _LoginScreenState();
}

class _LoginScreenState extends State<LoginScreen> {
  final _formKey = GlobalKey<FormState>();
  final _usernameController = TextEditingController();
  final _passwordController = TextEditingController();
  bool _obscurePassword = true;

  @override
  void dispose() {
    _usernameController.dispose();
    _passwordController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.white,
      body: SafeArea(
        child: Padding(
          padding: const EdgeInsets.all(24.0),
          child: Column(
            children: [
              Expanded(
                child: Column(
                  mainAxisAlignment: MainAxisAlignment.center,
                  children: [
                    // Logo区域
                    Container(
                      width: 80,
                      height: 80,
                      decoration: BoxDecoration(
                        color: AppTheme.primaryRed,
                        borderRadius: BorderRadius.circular(20),
                      ),
                      child: const Icon(
                        Icons.favorite,
                        color: Colors.white,
                        size: 40,
                      ),
                    ),
                    const SizedBox(height: 32),
                    
                    Text(
                      '欢迎回来',
                      style: Theme.of(context).textTheme.headlineLarge,
                    ),
                    const SizedBox(height: 8),
                    Text(
                      '登录你的账号继续使用',
                      style: Theme.of(context).textTheme.bodyMedium,
                    ),
                    const SizedBox(height: 48),
                    
                    // 登录表单
                    Form(
                      key: _formKey,
                      child: Column(
                        children: [
                          TextFormField(
                            controller: _usernameController,
                            decoration: const InputDecoration(
                              labelText: '用户名',
                              prefixIcon: Icon(Icons.person_outline),
                            ),
                            validator: (value) {
                              if (value == null || value.isEmpty) {
                                return '请输入用户名';
                              }
                              return null;
                            },
                          ),
                          const SizedBox(height: 16),
                          
                          TextFormField(
                            controller: _passwordController,
                            obscureText: _obscurePassword,
                            decoration: InputDecoration(
                              labelText: '密码',
                              prefixIcon: const Icon(Icons.lock_outline),
                              suffixIcon: IconButton(
                                onPressed: () {
                                  setState(() {
                                    _obscurePassword = !_obscurePassword;
                                  });
                                },
                                icon: Icon(_obscurePassword
                                    ? Icons.visibility_off
                                    : Icons.visibility),
                              ),
                            ),
                            validator: (value) {
                              if (value == null || value.isEmpty) {
                                return '请输入密码';
                              }
                              return null;
                            },
                          ),
                          const SizedBox(height: 32),
                          
                          // 登录按钮
                          SizedBox(
                            width: double.infinity,
                            child: Consumer<AuthProvider>(
                              builder: (context, authProvider, child) {
                                return ElevatedButton(
                                  onPressed: authProvider.isLoading
                                      ? null
                                      : _handleLogin,
                                  child: authProvider.isLoading
                                      ? const SizedBox(
                                          height: 20,
                                          width: 20,
                                          child: CircularProgressIndicator(
                                            strokeWidth: 2,
                                            valueColor: AlwaysStoppedAnimation<Color>(Colors.white),
                                          ),
                                        )
                                      : const Text('登录'),
                                );
                              },
                            ),
                          ),
                          
                          // 错误提示
                          Consumer<AuthProvider>(
                            builder: (context, authProvider, child) {
                              if (authProvider.errorMessage != null) {
                                return Container(
                                  margin: const EdgeInsets.only(top: 16),
                                  padding: const EdgeInsets.all(12),
                                  decoration: BoxDecoration(
                                    color: Colors.red[50],
                                    borderRadius: BorderRadius.circular(8),
                                    border: Border.all(color: Colors.red[200]!),
                                  ),
                                  child: Row(
                                    children: [
                                      Icon(Icons.error_outline, 
                                          color: Colors.red[600], size: 20),
                                      const SizedBox(width: 8),
                                      Expanded(
                                        child: Text(
                                          authProvider.errorMessage!,
                                          style: TextStyle(
                                            color: Colors.red[600],
                                            fontSize: 14,
                                          ),
                                        ),
                                      ),
                                    ],
                                  ),
                                );
                              }
                              return const SizedBox.shrink();
                            },
                          ),
                        ],
                      ),
                    ),
                  ],
                ),
              ),
              
              // 注册链接
              Row(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  const Text('还没有账号？'),
                  TextButton(
                    onPressed: () {
                      Navigator.of(context).push(
                        MaterialPageRoute(
                          builder: (context) => const RegisterScreen(),
                        ),
                      );
                    },
                    child: const Text('立即注册'),
                  ),
                ],
              ),
            ],
          ),
        ),
      ),
    );
  }

  Future<void> _handleLogin() async {
    if (!_formKey.currentState!.validate()) return;

    final authProvider = Provider.of<AuthProvider>(context, listen: false);
    authProvider.clearError();

    final success = await authProvider.login(
      _usernameController.text.trim(),
      _passwordController.text,
    );

    if (success && mounted) {
      Navigator.of(context).pushReplacement(
        MaterialPageRoute(
          builder: (context) => const MainNavigation(),
        ),
      );
    }
  }
}
```

**信息流页面：**
```dart
// lib/screens/feed/feed_screen.dart
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:pull_to_refresh/pull_to_refresh.dart';
import '../../providers/post_provider.dart';
import '../../widgets/post/post_card.dart';
import '../../config/app_theme.dart';

class FeedScreen extends StatefulWidget {
  const FeedScreen({super.key});

  @override
  State<FeedScreen> createState() => _FeedScreenState();
}

class _FeedScreenState extends State<FeedScreen> {
  final RefreshController _refreshController = RefreshController();

  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addPostFrameCallback((_) {
      Provider.of<PostProvider>(context, listen: false)
          .loadFeedPosts(refresh: true);
    });
  }

  @override
  void dispose() {
    _refreshController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('发现'),
        actions: [
          IconButton(
            onPressed: () {
              // TODO: 搜索功能
            },
            icon: const Icon(Icons.search),
          ),
        ],
      ),
      body: Consumer<PostProvider>(
        builder: (context, postProvider, child) {
          if (postProvider.posts.isEmpty && postProvider.isLoading) {
            return const Center(child: CircularProgressIndicator());
          }

          return SmartRefresher(
            controller: _refreshController,
            enablePullDown: true,
            enablePullUp: true,
            onRefresh: () async {
              await postProvider.loadFeedPosts(refresh: true);
              _refreshController.refreshCompleted();
            },
            onLoading: () async {
              await postProvider.loadFeedPosts();
              if (postProvider.hasMore) {
                _refreshController.loadComplete();
              } else {
                _refreshController.loadNoData();
              }
            },
            child: ListView.separated(
              itemCount: postProvider.posts.length,
              separatorBuilder: (context, index) => const Divider(height: 8),
              itemBuilder: (context, index) {
                final post = postProvider.posts[index];
                return PostCard(
                  post: post,
                  onLike: () => postProvider.toggleLike(post.id),
                  onComment: () {
                    // TODO: 跳转评论页面
                  },
                );
              },
            ),
          );
        },
      ),
    );
  }
}
```

#### 📅 第13天：小红书风格UI组件

**文章卡片组件：**
```dart
// lib/widgets/post/post_card.dart
import 'package:flutter/material.dart';
import 'package:cached_network_image/cached_network_image.dart';
import '../../models/post.dart';
import '../../config/app_theme.dart';
import '../common/user_avatar.dart';

class PostCard extends StatelessWidget {
  final Post post;
  final VoidCallback onLike;
  final VoidCallback onComment;

  const PostCard({
    super.key,
    required this.post,
    required this.onLike,
    required this.onComment,
  });

  @override
  Widget build(BuildContext context) {
    return Container(
      margin: const EdgeInsets.symmetric(horizontal: 12, vertical: 6),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(12),
        boxShadow: [
          BoxShadow(
            color: Colors.black.withOpacity(0.05),
            blurRadius: 10,
            offset: const Offset(0, 2),
          ),
        ],
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          // 用户信息头部
          Padding(
            padding: const EdgeInsets.all(16),
            child: Row(
              children: [
                UserAvatar(
                  user: post.user,
                  radius: 20,
                ),
                const SizedBox(width: 12),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        post.user.displayName,
                        style: Theme.of(context).textTheme.titleMedium,
                      ),
                      Text(
                        post.timeAgo,
                        style: Theme.of(context).textTheme.bodySmall,
                      ),
                    ],
                  ),
                ),
                IconButton(
                  onPressed: () {
                    // TODO: 更多操作
                  },
                  icon: const Icon(Icons.more_horiz),
                ),
              ],
            ),
          ),
          
          // 内容文本
          if (post.content.isNotEmpty)
            Padding(
              padding: const EdgeInsets.symmetric(horizontal: 16),
              child: Text(
                post.content,
                style: Theme.of(context).textTheme.bodyLarge,
              ),
            ),
          
          // 图片网格
          if (post.hasImages)
            Padding(
              padding: const EdgeInsets.all(16),
              child: _buildImageGrid(),
            ),
          
          // 统计信息和操作按钮
          Padding(
            padding: const EdgeInsets.all(16),
            child: Column(
              children: [
                // 统计信息
                Row(
                  children: [
                    Text(
                      '${post.viewsCount} 浏览',
                      style: Theme.of(context).textTheme.bodySmall,
                    ),
                    if (post.likesCount > 0) ...[
                      const SizedBox(width: 16),
                      Text(
                        '${post.likesCount} 赞',
                        style: Theme.of(context).textTheme.bodySmall,
                      ),
                    ],
                    if (post.commentsCount > 0) ...[
                      const SizedBox(width: 16),
                      Text(
                        '${post.commentsCount} 评论',
                        style: Theme.of(context).textTheme.bodySmall,
                      ),
                    ],
                  ],
                ),
                const SizedBox(height: 12),
                
                // 操作按钮
                Row(
                  children: [
                    _ActionButton(
                      icon: post.isLiked ? Icons.favorite : Icons.favorite_border,
                      label: '赞',
                      isActive: post.isLiked,
                      onTap: onLike,
                    ),
                    const SizedBox(width: 24),
                    _ActionButton(
                      icon: Icons.chat_bubble_outline,
                      label: '评论',
                      onTap: onComment,
                    ),
                    const SizedBox(width: 24),
                    _ActionButton(
                      icon: Icons.share_outlined,
                      label: '分享',
                      onTap: () {
                        // TODO: 分享功能
                      },
                    ),
                    const Spacer(),
                    _ActionButton(
                      icon: Icons.bookmark_border,
                      label: '收藏',
                      onTap: () {
                        // TODO: 收藏功能
                      },
                    ),
                  ],
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildImageGrid() {
    final images = post.imageUrls!;
    
    if (images.length == 1) {
      return ClipRRect(
        borderRadius: BorderRadius.circular(8),
        child: CachedNetworkImage(
          imageUrl: images[0],
          fit: BoxFit.cover,
          height: 200,
          width: double.infinity,
        ),
      );
    }
    
    // 多图网格布局
    return GridView.builder(
      shrinkWrap: true,
      physics: const NeverScrollableScrollPhysics(),
      gridDelegate: SliverGridDelegateWithFixedCrossAxisCount(
        crossAxisCount: images.length == 4 ? 2 : 3,
        crossAxisSpacing: 4,
        mainAxisSpacing: 4,
      ),
      itemCount: images.length,
      itemBuilder: (context, index) {
        return ClipRRect(
          borderRadius: BorderRadius.circular(8),
          child: CachedNetworkImage(
            imageUrl: images[index],
            fit: BoxFit.cover,
          ),
        );
      },
    );
  }
}

class _ActionButton extends StatelessWidget {
  final IconData icon;
  final String label;
  final bool isActive;
  final VoidCallback onTap;

  const _ActionButton({
    required this.icon,
    required this.label,
    this.isActive = false,
    required this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    return GestureDetector(
      onTap: onTap,
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          Icon(
            icon,
            size: 20,
            color: isActive ? AppTheme.primaryRed : AppTheme.textTertiary,
          ),
          const SizedBox(width: 4),
          Text(
            label,
            style: TextStyle(
              fontSize: 14,
              color: isActive ? AppTheme.primaryRed : AppTheme.textTertiary,
            ),
          ),
        ],
      ),
    );
  }
}
```

### 第四阶段：容器化部署（第14-15天）

#### 📅 第14天：Docker容器化

**Spring Boot Dockerfile：**
```dockerfile
# 后端 Dockerfile
FROM openjdk:17-jdk-slim as build

WORKDIR /app
COPY pom.xml .
COPY src ./src

RUN apt-get update && apt-get install -y maven
RUN mvn clean package -DskipTests

FROM openjdk:17-jre-slim

WORKDIR /app
COPY --from=build /app/target/xhs-api-*.jar app.jar

EXPOSE 8080

ENV SPRING_PROFILES_ACTIVE=prod

ENTRYPOINT ["java", "-jar", "app.jar"]
```

**Flutter Dockerfile：**
```dockerfile
# Flutter Web Dockerfile (如需Web版本)
FROM cirrusci/flutter:stable as build

WORKDIR /app
COPY pubspec.* ./
RUN flutter pub get

COPY . .
RUN flutter build web

FROM nginx:alpine
COPY --from=build /app/build/web /usr/share/nginx/html
COPY nginx.conf /etc/nginx/nginx.conf

EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

**Docker Compose 开发环境：**
```yaml
# docker-compose.yml
version: '3.8'

services:
  mysql:
    image: mysql:8.0
    environment:
      MYSQL_ROOT_PASSWORD: 123456
      MYSQL_DATABASE: xhs_dev
    ports:
      - "3306:3306"
    volumes:
      - mysql_data:/var/lib/mysql
      - ./init.sql:/docker-entrypoint-initdb.d/init.sql
    command: --default-authentication-plugin=mysql_native_password

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data

  xhs-api:
    build: ./xhs-api
    ports:
      - "8080:8080"
    depends_on:
      - mysql
      - redis
    environment:
      - SPRING_PROFILES_ACTIVE=docker
      - DB_HOST=mysql
      - DB_PORT=3306
      - DB_NAME=xhs_dev
      - DB_USERNAME=root
      - DB_PASSWORD=123456
      - REDIS_HOST=redis
      - REDIS_PORT=6379
    volumes:
      - ./logs:/app/logs
      - ./uploads:/app/uploads

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - xhs-api

volumes:
  mysql_data:
  redis_data:
```

#### 📅 第15天：Kubernetes部署配置

**Kubernetes配置文件：**
```yaml
# k8s/namespace.yaml
apiVersion: v1
kind: Namespace
metadata:
  name: xhs-app
---
# k8s/mysql-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: mysql
  namespace: xhs-app
spec:
  replicas: 1
  selector:
    matchLabels:
      app: mysql
  template:
    metadata:
      labels:
        app: mysql
    spec:
      containers:
      - name: mysql
        image: mysql:8.0
        ports:
        - containerPort: 3306
        env:
        - name: MYSQL_ROOT_PASSWORD
          value: "your-secure-password"
        - name: MYSQL_DATABASE
          value: "xhs_prod"
        volumeMounts:
        - name: mysql-storage
          mountPath: /var/lib/mysql
      volumes:
      - name: mysql-storage
        persistentVolumeClaim:
          claimName: mysql-pvc
---
apiVersion: v1
kind: Service
metadata:
  name: mysql-service
  namespace: xhs-app
spec:
  selector:
    app: mysql
  ports:
  - port: 3306
    targetPort: 3306
  type: ClusterIP
---
# k8s/xhs-api-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: xhs-api
  namespace: xhs-app
spec:
  replicas: 3
  selector:
    matchLabels:
      app: xhs-api
  template:
    metadata:
      labels:
        app: xhs-api
    spec:
      containers:
      - name: xhs-api
        image: your-registry/xhs-api:latest
        ports:
        - containerPort: 8080
        env:
        - name: SPRING_PROFILES_ACTIVE
          value: "k8s"
        - name: DB_HOST
          value: "mysql-service"
        - name: DB_PASSWORD
          valueFrom:
            secretKeyRef:
              name: mysql-secret
              key: password
        resources:
          requests:
            memory: "512Mi"
            cpu: "250m"
          limits:
            memory: "1Gi"
            cpu: "500m"
        livenessProbe:
          httpGet:
            path: /actuator/health
            port: 8080
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /actuator/health/readiness
            port: 8080
          initialDelaySeconds: 30
          periodSeconds: 5
---
apiVersion: v1
kind: Service
metadata:
  name: xhs-api-service
  namespace: xhs-app
spec:
  selector:
    app: xhs-api
  ports:
  - port: 80
    targetPort: 8080
  type: ClusterIP
---
# k8s/ingress.yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: xhs-ingress
  namespace: xhs-app
  annotations:
    kubernetes.io/ingress.class: "nginx"
    cert-manager.io/cluster-issuer: "letsencrypt-prod"
    nginx.ingress.kubernetes.io/ssl-redirect: "true"
spec:
  tls:
  - hosts:
    - api.your-domain.com
    secretName: xhs-tls
  rules:
  - host: api.your-domain.com
    http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: xhs-api-service
            port:
              number: 80
```

## 🎯 部署指导和最佳实践

### 本地开发环境搭建
```bash
# 1. 启动开发数据库
docker-compose up mysql redis -d

# 2. 启动Spring Boot后端
cd xhs-api
mvn spring-boot:run

# 3. 启动Flutter开发
cd xhs_app
flutter run
```

### 生产环境部署
```bash
# 1. 构建镜像
docker build -t your-registry/xhs-api:v1.0 ./xhs-api

# 2. 推送到镜像仓库
docker push your-registry/xhs-api:v1.0

# 3. 部署到Kubernetes
kubectl apply -f k8s/

# 4. 检查部署状态
kubectl get pods -n xhs-app
kubectl get services -n xhs-app
```

## 🔧 迁移后的技术优势

### 性能提升
- **移动端体验**: Flutter原生性能，60fps流畅动画
- **API响应**: Spring Boot高并发处理能力
- **数据库优化**: JPA自动优化和连接池管理
- **缓存策略**: Redis缓存热点数据

### 可扩展性
- **微服务架构**: 后续可拆分为多个服务
- **容器化部署**: 支持弹性伸缩
- **云原生**: Kubernetes编排管理
- **跨平台**: iOS + Android双端支持

### 开发效率
- **热重载**: Flutter秒级开发调试
- **自动文档**: Swagger API文档
- **类型安全**: Dart和Java强类型系统
- **测试友好**: 完整的单元测试和集成测试支持

## 🎯 迁移总结

通过这份15天的迁移方案，你将获得：

✅ **现代化的移动应用架构**  
✅ **高性能的Spring Boot API后端**  
✅ **容器化的云原生部署**  
✅ **完整的开发工具链和最佳实践**

这个迁移方案将原有的Web项目升级为真正的移动端社交应用，具备了商业级产品的技术基础和可扩展性。

---

**迁移完成后，你将拥有一个完整的现代化社交平台，Ready for Production! 🚀**